"""소유 시험 프로세스와 임시 HTTP 포트만 제어합니다."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from controls import Controller,owned_processes,operate_owned
from server import make_server

class BoundaryTests(unittest.TestCase):
    def test_real_owned_process_memory_pause_resume_and_stop(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);script=root/'fixture.py';counter=root/'counter'
            script.write_text('import time\nfrom pathlib import Path\np=Path(__file__).parent\ni=0\nwhile not (p/"중지요청").exists():\n i+=1\n (p/"counter").write_text(str(i))\n time.sleep(.04)\n',encoding='utf-8')
            child=subprocess.Popen([sys._base_executable,'-B','-X','utf8',str(script),'--worker'])
            try:
                end=time.time()+10
                while not counter.exists() and time.time()<end:time.sleep(.05)
                c=Controller(root,lambda:owned_processes([script]),lambda:{'job':{'next_run_at':'pending'},'training':{'status':'waiting_new_data'}},operate_owned)
                run=c.view()['run_id'];self.assertIsNotNone(run);c.command('pause',run)
                first=counter.read_text();time.sleep(.2);self.assertEqual(counter.read_text(),first)
                c.command('resume',run);time.sleep(.2);self.assertGreater(int(counter.read_text()),int(first))
                c.command('pause',run);c.command('stop',run);child.wait(timeout=10)
                self.assertTrue((root/'중지요청').exists());self.assertEqual(c.view()['phase'],'stopped')
            finally:
                if child.poll() is None:
                    # 이 시험에서 직접 만든 자식만 정리합니다.
                    try:__import__('psutil').Process(child.pid).resume()
                    except Exception:pass
                    (root/'중지요청').write_text('fixture cleanup',encoding='utf-8');child.wait(timeout=10)

    def test_http_origin_token_run_id_and_old_jobs_blocked(self):
        class Fake:
            token='fixture-token'
            def __init__(self):self.calls=[]
            def view(self):return {'display':{'command_token':self.token}}
            def command(self,p):
                if p['run_id']!='fixture-run':raise ValueError('실행 불일치')
                self.calls.append(p);return {'phase':'paused'}
        fake=Fake();server=make_server(0,fake);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        origin=f'http://127.0.0.1:{server.server_port}'
        def post(path='/api/control',token='fixture-token',source=None,run='fixture-run'):
            req=urllib.request.Request(origin+path,data=json.dumps({'action':'pause','run_id':run}).encode(),headers={'Content-Type':'application/json','Origin':source or origin,'X-Command-Token':token})
            try:return urllib.request.urlopen(req,timeout=5).status
            except urllib.error.HTTPError as e:return e.code
        try:
            self.assertEqual(post(token='wrong'),403);self.assertEqual(post(source='http://example.invalid'),403)
            self.assertEqual(post(run='other-run'),409);self.assertEqual(post(path='/api/jobs'),404)
            self.assertEqual(post(),202);self.assertEqual(len(fake.calls),1)
            self.assertEqual(urllib.request.urlopen(origin+'/',timeout=5).status,200)
        finally:server.shutdown();server.server_close();thread.join(5)
if __name__=='__main__':unittest.main(verbosity=2)
