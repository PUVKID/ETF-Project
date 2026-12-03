"""현재 6차 실행을 유지하는 loopback 전용 화면·제어 서버입니다."""
import argparse
import importlib.util
import json
import mimetypes
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit,parse_qs,unquote
from controls import Controller,owned_processes,operate_owned
from recovery import atomic_json,file_hash

ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parent;PRIVATE=PROJECT/'1차/work/비공개';WORK=ROOT/'work'
SPEC=importlib.util.spec_from_file_location('etf_display_backend',PROJECT/'6차/src/__init__.py',submodule_search_locations=[str(PROJECT/'6차/src')])
BACKEND=importlib.util.module_from_spec(SPEC);sys.modules[SPEC.name]=BACKEND;SPEC.loader.exec_module(BACKEND)
from etf_display_backend.runtime import load_state,is_busy
from etf_display_backend.autotrading import account_view,trade_page
from etf_display_backend.core import read_json
from etf_display_backend.paper import ACCOUNT

SCRIPTS=[PROJECT/'6차/run_pipeline.py',PROJECT/'8차/전략비교.py']
def inspect_owned():
    rows=owned_processes(SCRIPTS);main=[r for r in rows if Path(r['script']).name!='전략비교.py']
    if len(main)>1:raise ValueError('둘 이상의 운용 작업자를 발견해 제어를 거부합니다')
    return rows if main else []

def checkpoint_summary():
    p=PRIVATE/'체크포인트/latest.json'
    try:
        pointer=json.loads(p.read_text('utf-8-sig'));model=Path(pointer['checkpoint'])
        if model.resolve().parent!=(PRIVATE/'체크포인트').resolve():raise ValueError('저장본 경로 이탈')
        size=sum(f.stat().st_size for f in model.iterdir() if f.is_file())
        receipt=WORK/'복구'/f"모델-{pointer['round']}.json"
        return {'status':'receipt_available' if receipt.exists() else 'legacy_weights','saved_at':pointer['saved_at'],'round':pointer['round'],'bytes':size,'note':'완료 가중치 재사용; 과거 optimizer·코드·런타임 완전 복원 영수증 없음' if not receipt.exists() else '완료 모델 영수증 있음 · 재사용 직전 동일 조건·모든 파일 검사 필요'}
    except Exception as e:return {'status':'unavailable','note':str(e)}

def verify_legacy_weights():
    pointer=read_json(PRIVATE/'체크포인트/latest.json',{})
    model=Path(pointer['checkpoint']).resolve()
    if model.parent!=(PRIVATE/'체크포인트').resolve() or not (model/'config.json').is_file() or not pointer.get('sha256'):raise ValueError('완료 가중치 검증 불가')
    for name,digest in pointer['sha256'].items():
        p=(model/name).resolve()
        if p.parent!=model or file_hash(p)!=digest:raise ValueError('완료 가중치 무결성 불일치')
    return pointer

class Display:
    def __init__(self,private=PRIVATE,inspect=inspect_owned,state=load_state,operate=operate_owned):
        self.private=private;self.source=state;self.token=secrets.token_urlsafe(32);self.mutex=threading.Lock()
        self.control=Controller(private,inspect,state,operate,WORK/'제어상태_비공개.json')
        self.cache={};self.last_ok=0.0;self.error=None;self.shutdown=threading.Event();self.checkpoint=checkpoint_summary()
        self.last_checkpoint_check=0.0;self.storage=[]
    def update(self):
        try:
            s=self.source();s['worker_alive']=is_busy();s['paper']=account_view(read_json(ACCOUNT))
            if self.control.saved['phase']=='starting' and self.control.targets():
                self.control.saved.update(phase='running');self.control.persist()
            self.control.tick()
            if time.monotonic()-self.last_checkpoint_check>30:
                self.checkpoint=checkpoint_summary();self.last_checkpoint_check=time.monotonic()
                self.storage=[]
                for drive in ('C:/','E:/'):
                    try:
                        usage=shutil.disk_usage(drive);self.storage.append({'drive':drive[:2],'used':usage.used,'total':usage.total,'free':usage.free})
                    except OSError:pass
            self.cache=s;self.last_ok=time.time();self.error=None
        except Exception as e:self.error=str(e)
    def view(self):
        try:c=self.control.view()
        except Exception as e:c={'phase':'identity_changed','run_id':None,'message':str(e)}
        result=dict(self.cache)
        result['display']={'observed_at':self.last_ok,'age_seconds':time.time()-self.last_ok,'error':self.error,'control':c,'command_token':self.token,'checkpoint':self.checkpoint,'storage':list(self.storage),'poll_seconds':1,'measurement_note':'화면 확인 1초 / 원래 수집·학습 발행 간격은 별도'}
        try:
            counts=read_json(WORK/'학습재사용_비공개.json',{})
            if any(t['pid']==counts.get('worker_pid') and t['created']==counts.get('worker_created') for t in c.get('targets',[])):result['display']['fit_counts']=counts
        except Exception:pass
        try:result['comparison']=read_json(PROJECT/'8차/work/현재비교_비공개.json',{})
        except Exception:result['comparison']={}
        return result
    def command(self,payload):
        if not self.mutex.acquire(False):raise ValueError('다른 제어 요청 처리 중')
        try:
            if self.error or time.time()-self.last_ok>5:raise ValueError('최신 실행 상태 확인 후 제어할 수 있습니다')
            action=payload['action']
            if action in ('pause','resume','stop'):return self.control.command(action,payload['run_id'])
            if action!='restart':raise ValueError('지원하지 않는 작업')
            if self.control.saved['phase']=='starting' or payload['run_id'] is not None or self.control.targets() or is_busy():raise ValueError('실행 중이거나 시작 중인 작업이 있어 새 시작을 거부합니다')
            verify_legacy_weights()
            # 이 함수는 사용자 버튼의 토큰·실행 확인 후에만 호출됩니다.
            (self.private/'중지요청').unlink(missing_ok=True)
            self.control.saved.update(phase='starting',paused_targets=[],message='완료 가중치에서 새 실행 · optimizer 중간 복원 아님');self.control.persist()
            try:
                with (WORK/'새실행_비공개.log').open('a',encoding='utf-8') as output:
                    self.process=subprocess.Popen([str(PROJECT/'1차/.venv/Scripts/python.exe'),'-B','-X','utf8',str(PROJECT/'6차/run_pipeline.py'),'start'],cwd=PROJECT/'6차',stdout=output,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            except Exception:
                atomic_json(self.private/'중지요청',{'source':'새 실행 생성 실패 후 기존 중지 의사 보존'})
                self.control.saved.update(phase='stopped');self.control.persist();raise
            return self.control.view()
        finally:self.mutex.release()

def make_server(port=8879,display=None):
    display=display or Display();web=ROOT/'web'
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a):pass
        def valid_host(self):return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'
        def send(self,status,data,kind='application/json; charset=utf-8'):
            raw=data if isinstance(data,bytes) else json.dumps(data,ensure_ascii=False,allow_nan=False).encode()
            self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(raw)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'; base-uri 'none'");self.end_headers();self.wfile.write(raw)
        def do_GET(self):
            if not self.valid_host():self.send(403,{'error':'호스트 불일치'});return
            parsed=urlsplit(self.path)
            if parsed.path=='/api/state':self.send(200,display.view());return
            if parsed.path=='/api/trades':
                try:
                    q=parse_qs(parsed.query);self.send(200,trade_page(read_json(ACCOUNT,{}),int(q.get('offset',['0'])[0]),int(q.get('limit',['50'])[0]),q.get('side',['all'])[0]))
                except Exception as e:self.send(400,{'error':str(e)})
                return
            p=(web/('index.html' if parsed.path=='/' else unquote(parsed.path).lstrip('/'))).resolve()
            if web.resolve() not in p.parents or not p.is_file():self.send(404,{'error':'파일 없음'});return
            kind=mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
            if p.suffix in ('.js','.html','.css'):kind+='; charset=utf-8'
            self.send(200,p.read_bytes(),kind)
        def do_POST(self):
            if not self.valid_host() or self.headers.get('Origin')!=f'http://{self.headers.get("Host")}' or not secrets.compare_digest(self.headers.get('X-Command-Token',''),display.token):self.send(403,{'error':'같은 출처·명령 토큰 필요'});return
            if urlsplit(self.path).path!='/api/control':self.send(404,{'error':'변경 API 없음'});return
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 0<size<=2048 or self.headers.get_content_type()!='application/json':raise ValueError('JSON 요청 크기 오류')
                payload=json.loads(self.rfile.read(size).decode('utf-8'))
                if not isinstance(payload,dict) or set(payload)!={'action','run_id'}:raise ValueError('작업·실행 ID 필요')
                self.send(202,{'accepted':True,'control':display.command(payload)})
            except Exception as e:self.send(409,{'accepted':False,'error':str(e)})
    server=ThreadingHTTPServer(('127.0.0.1',port),Handler);server.daemon_threads=True;server.display=display
    return server

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8879);args=parser.parse_args();WORK.mkdir(exist_ok=True)
    server=make_server(args.port)
    def observe():
        while not server.display.shutdown.is_set():server.display.update();server.display.shutdown.wait(1)
    threading.Thread(target=observe,daemon=True).start()
    try:server.serve_forever()
    finally:server.display.shutdown.set();server.server_close()
if __name__=='__main__':main()
