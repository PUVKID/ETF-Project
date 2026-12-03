"""실제 원장·실행을 제어하지 않는 계약 검사입니다."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

from recovery import save_bundle, restore_bundle, fingerprint, cached_fit
from controls import Controller

class RecoveryTests(unittest.TestCase):
    def test_completed_analysis_reused_and_changed_output_recomputed(self):
        from recovery import cached_stage
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);calls=[];stats={}
            def compute():calls.append(1);return {'prediction':[2,3],'mae':0.5}
            for _ in range(2):cached_stage({'input':'a'},root/'stage.json',root/'result.json',compute,stats)
            self.assertEqual(len(calls),1);self.assertEqual(stats['reused_analysis'],1)
            (root/'result.json').write_text('{}')
            cached_stage({'input':'a'},root/'stage.json',root/'result.json',compute,stats)
            self.assertEqual(len(calls),2)
    def test_changed_preprocessing_is_not_reused(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);model=root/'model';model.mkdir();calls=[]
            context={'input':'a','code':'b','split':'c','settings':{},'seed':1,'runtime':'x'}
            def fit():calls.append(1);(model/'model.json').write_text('{}');return 0
            cached_fit(context,{'scale':1},root/'receipt.json',model,fit,lambda p:0,{})
            cached_fit(context,{'scale':2},root/'receipt.json',model,fit,lambda p:0,{})
            self.assertEqual(len(calls),2)
    def test_empty_stage_is_not_complete(self):
        from recovery import save_stage
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):save_stage([],{},Path(d)/'stage.json')
    def test_interruption_then_model_reuse_counts_actual_fits(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);model=root/'model';model.mkdir();calls=[]
            context={'input':'a','code':'b','split':'c','settings':{},'seed':1,'runtime':'x'}
            def fit():
                calls.append('fit');(model/'model.json').write_text('{"weight":7}');return 7
            def load(path):return json.loads((path/'model.json').read_text())['weight']
            stats={};self.assertEqual(cached_fit(context,{},root/'receipt.json',model,fit,load,stats),7)
            # 함수 객체·상태를 버린 뒤 파일만으로 복원합니다.
            fresh={};self.assertEqual(cached_fit(context,{},root/'receipt.json',model,fit,load,fresh),7)
            self.assertEqual(calls,['fit']);self.assertEqual(stats['new_fit'],1);self.assertEqual(fresh['reused_fit'],1)

    def test_model_and_preprocess_restore_then_corruption_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);model=root/'model';model.mkdir();(model/'model.json').write_text('{"weight":4}')
            context={'input':'abc','code':'def','split':[1,2],'settings':{'lr':1e-6},'seed':42,'runtime':'fixture-v1'}
            receipt=save_bundle(model,context,{'scale':3},root/'receipt.json')
            restored=restore_bundle(root/'receipt.json',context)
            self.assertEqual(json.loads((restored/'model.json').read_text())['weight'],4)
            with self.assertRaises(ValueError):restore_bundle(root/'receipt.json',{**context,'seed':43})
            (model/'model.json').write_text('{"weight":5}')
            with self.assertRaises(ValueError):restore_bundle(root/'receipt.json',context)

class ControlTests(unittest.TestCase):
    def test_owned_supervisor_keeps_identity_during_worker_backoff(self):
        from controls import owned_processes
        from unittest.mock import patch
        from types import SimpleNamespace
        script=Path(__file__).parent/'fixture.py'
        row=SimpleNamespace(pid=101,info={'pid':101,'ppid':100,'create_time':3.0,'cmdline':['python.exe',str(script),'start'],'name':'python.exe'})
        with patch('psutil.process_iter',return_value=[row]):self.assertEqual(len(owned_processes([script])),1)

    def test_pause_not_accepted_while_training_has_no_memory_pause_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            c=Controller(Path(d),lambda:[{'pid':1,'created':1,'script':'fixture'}],lambda:{'job':{},'training':{'status':'training'}},lambda *a:self.fail('수집학습중 pause 호출'))
            with self.assertRaises(ValueError):c.command('pause',c.view()['run_id'])
            self.assertEqual(c.view()['phase'],'running')
    def test_partial_resume_rolls_back_to_same_paused_state(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[];targets=[{'pid':1,'created':1.0,'script':'fixture'},{'pid':2,'created':1.0,'script':'fixture'}]
            def op(action,t):
                calls.append((action,t['pid']))
                if action=='resume' and t['pid']==2:raise OSError('fixture resume failed')
            c=Controller(Path(d),lambda:targets,lambda:{'job':{'next_run_at':'future'},'training':{'status':'waiting_new_data'}},op)
            run=c.view()['run_id'];c.command('pause',run)
            with self.assertRaises(OSError):c.command('resume',run)
            self.assertEqual(c.view()['phase'],'paused')
            self.assertEqual(calls[-1],('suspend',1))
    def test_pause_resume_requires_same_instance_and_preserves_stop(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[];targets=[{'pid':123,'created':1.0,'script':'fixture'}]
            c=Controller(Path(d),lambda:targets,lambda:{'job':{'next_run_at':'future'},'training':{'status':'waiting_new_data'}},lambda action,t:calls.append((action,t['pid'])))
            run=c.view()['run_id'];c.command('pause',run);self.assertEqual(c.view()['phase'],'paused')
            self.assertEqual(calls,[('suspend',123)])
            with self.assertRaises(ValueError):c.command('pause',run)
            targets[0]['created']=2.0
            with self.assertRaises(ValueError):c.command('resume',run)
            self.assertEqual(len(calls),1)

    def test_stop_before_resume_and_no_automatic_clear(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);calls=[];targets=[{'pid':123,'created':1.0,'script':'fixture'}]
            def op(action,t):
                if action=='resume':self.assertTrue((root/'중지요청').exists())
                calls.append(action)
            c=Controller(root,lambda:targets,lambda:{'job':{'next_run_at':'future'},'training':{'status':'waiting_new_data'}},op)
            run=c.view()['run_id'];c.command('pause',run);c.command('stop',run)
            self.assertEqual(calls,['suspend','resume']);self.assertTrue((root/'중지요청').exists())
            c.tick();self.assertTrue((root/'중지요청').exists())

if __name__=='__main__':unittest.main(verbosity=2)
