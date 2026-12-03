"""고정 소유 스크립트의 PID·생성시각을 매 변경 직전 확인하는 외부 제어입니다."""
import json
from pathlib import Path
import threading
import time
from recovery import atomic_json, fingerprint

class Controller:
    def __init__(self,private,inspect,state,operate,record=None):
        self.private=Path(private);self.inspect=inspect;self.state=state;self.operate=operate
        self.record=Path(record) if record else self.private/'제어상태9.json'
        self.lock=threading.RLock()
        self.saved=json.loads(self.record.read_text('utf-8')) if self.record.exists() else {'phase':'running','paused_targets':[],'paused_seconds':0.0}

    def targets(self):return sorted(self.inspect(),key=lambda x:x['pid'])
    def run_id(self,targets):return fingerprint(targets) if targets else None
    def persist(self):atomic_json(self.record,self.saved)
    def view(self):
        with self.lock:
            targets=self.targets();run=self.run_id(targets);phase=self.saved['phase']
            if phase in ('paused','pause_requested') and self.saved.get('run_id')!=run:phase='identity_changed'
            if not targets and phase not in ('paused','pause_requested','starting'):phase='stopped'
            return {'phase':phase,'run_id':run,'targets':targets,'paused_seconds':self.saved.get('paused_seconds',0.0), 'message':self.saved.get('message'), 'can_pause':self.safe(), 'stop_requested':(self.private/'중지요청').exists()}

    def checked(self,run):
        targets=self.targets()
        if not run or self.run_id(targets)!=run:raise ValueError('실행 인스턴스가 달라졌습니다. 상태를 다시 확인해 주세요')
        return targets

    def safe(self):
        state=self.state()
        return bool(state.get('job',{}).get('next_run_at')) and state.get('training',{}).get('status') in ('waiting_new_data','ready','completed','guard_rejected','stopped')

    def command(self,action,run):
        with self.lock:
            targets=self.checked(run);phase=self.view()['phase']
            if action=='pause':
                if phase!='running' or not self.safe() or (self.private/'중지요청').exists():raise ValueError('현재 일시정지를 요청할 수 없습니다')
                self.saved.update(phase='pause_requested',run_id=run,message='학습 main 대기에서 OS 메모리 일시정지 · 수집 I/O 완료 보장은 아님')
                self.persist();self.tick()
            elif action=='resume':
                if phase!='paused' or (self.private/'중지요청').exists():raise ValueError('같은 실행의 일시정지 상태에서만 재개할 수 있습니다')
                self.checked(self.saved['run_id'])
                done=[]
                try:
                    for t in self.saved['paused_targets']:self.operate('resume',t);done.append(t)
                except Exception:
                    failed=[]
                    for t in reversed(done):
                        try:self.operate('suspend',t)
                        except Exception:failed.append(t)
                    if failed:
                        self.saved.update(phase='partial_error',paused_targets=[t for t in targets if t not in failed],message='일부 재개·되돌림 실패 · 중지 요청으로 확인 필요')
                    else:self.saved.update(phase='paused',message='일부 재개 실패 · 이미 재개한 대상을 다시 일시정지했습니다')
                    self.persist();raise
                self.saved['paused_seconds']+=max(0,time.time()-self.saved['paused_at'])
                self.saved.update(phase='running',paused_targets=[],message='같은 실행을 재개했습니다')
                self.persist()
            elif action=='stop':
                if phase in ('stopping','stopped','identity_changed'):raise ValueError('이미 중지 요청했거나 실행 소유권을 확인할 수 없습니다')
                # 정지 파일을 먼저 저장해 재개한 작업이 새 fit/주문을 시작하지 않게 합니다.
                atomic_json(self.private/'중지요청',{'source':'사용자 대시보드 중지','at':time.time()})
                for t in list(self.saved['paused_targets']):
                    try:
                        self.operate('resume',t);self.saved['paused_targets'].remove(t);self.persist()
                    except Exception:
                        self.saved.update(phase='partial_error',message='중지 파일 보존 · 일부 메모리 재개 실패, 다시 중지 요청 필요');self.persist();raise
                self.saved.update(phase='stopping',paused_targets=[],message='협조적 중지 요청 중 · 미완료 학습은 이전 완료 저장본으로 복구')
                self.persist()
            else:raise ValueError('지원하지 않는 제어')
            return self.view()

    def tick(self):
        with self.lock:
            if self.saved['phase']!='pause_requested':return
            targets=self.checked(self.saved['run_id'])
            if (self.private/'중지요청').exists():
                self.saved.update(phase='stopping',message='외부 사용자 중지 요청을 보존합니다');self.persist();return
            if not self.safe():
                self.saved.update(phase='running',message='대기 경계가 바뀌어 일시정지를 취소했습니다. 대기 중 다시 요청해 주세요');self.persist();return
            done=[]
            try:
                for t in targets:self.operate('suspend',t);done.append(t)
                if not self.safe():raise ValueError('작업 경계가 바뀌어 일시정지를 보류했습니다')
                self.saved.update(phase='paused',paused_targets=targets,paused_at=time.time(),message='메모리에 같은 실행을 보존하여 일시정지했습니다')
                self.persist()
            except Exception:
                failed=[]
                for t in reversed(done):
                    try:self.operate('resume',t)
                    except Exception:failed.append(t)
                self.saved.update(phase='partial_error' if failed else 'running',paused_targets=failed,message='일시정지 도중 오류 · 소유 실행 확인 필요')
                self.persist()
                raise

def owned_processes(scripts):
    import psutil
    candidates=[]
    for p in psutil.process_iter(['pid','ppid','create_time','cmdline','name']):
        try:
            a=p.info['cmdline'] or []
            matches=[Path(x).resolve() for x in a if x.endswith('.py')]
            script=next((s for s in scripts if Path(s).resolve() in matches),None)
            if script and ('--worker' in a or any(x in a for x in ('start','train','refresh')) or Path(script).name=='전략비교.py') and (p.info['name'] or '').lower().startswith('python'):
                candidates.append({'pid':p.pid,'created':p.info['create_time'],'script':str(Path(script).resolve()),'parent':p.info['ppid']})
        except (psutil.Error,OSError):continue
    # venv 런처와 실제 Python을 중복 조작하지 않습니다.
    parents={p['parent'] for p in candidates}
    return [{k:v for k,v in p.items() if k!='parent'} for p in candidates if p['pid'] not in parents]

def operate_owned(action,target):
    import psutil
    p=psutil.Process(target['pid'])
    if p.create_time()!=target['created'] or str(Path(target['script']).resolve()) not in [str(Path(x).resolve()) for x in p.cmdline() if x.endswith('.py')]:raise ValueError('PID 생성시각·스크립트 불일치')
    if action=='suspend':p.suspend()
    elif action=='resume':p.resume()
    else:raise ValueError('프로세스 종료 명령은 지원하지 않습니다')
