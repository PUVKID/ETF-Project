"""완료 모델과 조건·전처리의 원자 영수증. 레거시 진행 숫자는 복구하지 않습니다."""
import hashlib
import json
import os
from pathlib import Path
import uuid

def fingerprint(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def file_hash(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as s:
        for block in iter(lambda:s.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def atomic_json(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    try:
        with temp.open('w',encoding='utf-8',newline='\n') as s:
            json.dump(value,s,ensure_ascii=False,indent=2,allow_nan=False);s.flush();os.fsync(s.fileno())
        os.replace(temp,path)
    finally:temp.unlink(missing_ok=True)

def inventory(root):
    root=Path(root).resolve();result={}
    for p in root.rglob('*'):
        if p.is_symlink() or p.is_junction():raise ValueError('복구 폴더 링크 거부')
        if p.is_file():result[p.relative_to(root).as_posix()]={'bytes':p.stat().st_size,'sha256':file_hash(p)}
    if not result:raise ValueError('모델 파일이 없습니다')
    return result

def save_bundle(model,context,preprocessing,receipt):
    for key in ('input','code','split','settings','seed','runtime'):
        if key not in context:raise ValueError('복구 조건 누락: '+key)
    model=Path(model).resolve();receipt=Path(receipt).resolve()
    if receipt==model or model in receipt.parents:raise ValueError('영수증은 모델 폴더 밖에 저장해야 합니다')
    value={'schema':1,'complete':True,'model_root':str(model),'context':context,'context_sha256':fingerprint(context),'preprocessing':preprocessing,'files':inventory(model)}
    value['receipt_sha256']=fingerprint(value)
    atomic_json(receipt,value);return value

def restore_bundle(receipt,expected_context):
    r=json.loads(Path(receipt).read_text('utf-8'));check=dict(r);digest=check.pop('receipt_sha256',None)
    if not r.get('complete') or digest!=fingerprint(check) or r.get('context_sha256')!=fingerprint(expected_context) or r.get('context')!=expected_context:raise ValueError('완료·복구 조건·영수증 불일치')
    root=Path(r['model_root']).resolve()
    if inventory(root)!=r['files']:raise ValueError('모델 파일 누락·변조·추가')
    return root

def save_stage(files,context,receipt):
    rows={str(Path(p).resolve()):{'bytes':Path(p).stat().st_size,'sha256':file_hash(p)} for p in files}
    if not rows:raise ValueError('완료 분석 산출물이 없습니다')
    atomic_json(receipt,{'complete':True,'context':context,'context_sha256':fingerprint(context),'files':rows})

def restore_stage(receipt,context):
    r=json.loads(Path(receipt).read_text('utf-8'))
    if not r.get('complete') or not r.get('files') or r['context_sha256']!=fingerprint(context) or r['context']!=context:raise ValueError('분석 단계 조건 불일치')
    for p,meta in r['files'].items():
        if Path(p).stat().st_size!=meta['bytes'] or file_hash(p)!=meta['sha256']:raise ValueError('분석 단계 산출물 변조')
    return list(r['files'])

def cached_fit(context,preprocessing,receipt,model,fit,load,stats):
    receipt=Path(receipt)
    if receipt.exists():
        try:
            saved=json.loads(receipt.read_text('utf-8'))
            if saved.get('preprocessing')!=preprocessing:raise ValueError('전처리 조건 변경')
            restored=restore_bundle(receipt,context)
            result=load(restored)
            stats['reused_fit']=stats.get('reused_fit',0)+1
            return result
        except (ValueError,OSError,KeyError,TypeError) as e:
            # 변조·불완전 저장본을 조용히 재사용하지 않습니다.
            atomic_json(receipt.with_suffix('.rejected.json'),{'reason':str(e),'context':fingerprint(context)})
    result=fit();save_bundle(model,context,preprocessing,receipt)
    stats['new_fit']=stats.get('new_fit',0)+1
    return result

def cached_stage(context,receipt,result_path,compute,stats):
    receipt=Path(receipt);result_path=Path(result_path)
    if receipt.exists():
        try:
            restored=restore_stage(receipt,context)
            if restored!=[str(result_path.resolve())]:raise ValueError('분석 산출물 대상 불일치')
            result=json.loads(result_path.read_text('utf-8'))
            stats['reused_analysis']=stats.get('reused_analysis',0)+1
            return result
        except (ValueError,OSError,KeyError,TypeError) as e:
            atomic_json(receipt.with_suffix('.rejected.json'),{'reason':str(e),'context':fingerprint(context)})
    result=compute();atomic_json(result_path,result);save_stage([result_path],context,receipt)
    stats['new_analysis']=stats.get('new_analysis',0)+1
    return result
