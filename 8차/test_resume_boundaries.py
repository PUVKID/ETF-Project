"""합성 계좌로 재개 경계만 검사한다. 실제 원장·시세·서버를 사용하지 않는다."""
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
_temporary=tempfile.TemporaryDirectory(prefix='etf-resume-fixture-')
with patch.dict(os.environ,{'ETF_PRIVATE_DIR':_temporary.name}):
    spec=importlib.util.spec_from_file_location('resume_fixture',ROOT/'검사.py')
    fixture_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(fixture_module)
lab=fixture_module.lab

class ResumeBoundaries(unittest.TestCase):
    def setUp(self):
        self.network=patch('socket.socket',side_effect=AssertionError('합성 검사에서 외부 연결 금지'))
        self.network.start();self.addCleanup(self.network.stop)
        self.account,self.market,self.signal,self.quote=fixture_module.fixture()
        self.fx={'rate':1.,'as_of':'2026-12-01'}
        self.state=lab.seed(self.account,self.market,'2026-12-02T14:29:00+00:00')
        lab.advance(self.state,self.signal,self.market,{'quotes':{}},self.fx,'2026-12-02T14:30:00+00:00')
    def run_at(self,time,quote=None,stopped=False):
        return lab.advance(self.state,self.signal,self.market,self.quote if quote is None else quote,self.fx,'2026-12-02T'+time+'+00:00',stopped=stopped)
    def assert_no_fill(self):
        self.assertTrue(all(not a['trades']for a in self.state['accounts'].values()))
    def test_stop_release_survives_json_and_rejects_pause_bar(self):
        self.run_at('14:32:10',stopped=True)
        self.state=json.loads(json.dumps(self.state))
        self.run_at('14:40:00');self.assert_no_fill()
    def test_new_monitor_session_rejects_pre_activation_bar(self):
        self.state=json.loads(json.dumps(self.state));self.state['monitor_session']='previous-process'
        self.run_at('14:32:10');self.assert_no_fill()
    def test_legacy_saved_state_waits_for_new_complete_bar(self):
        self.state.pop('monitor_session',None)
        self.run_at('14:32:10');self.assert_no_fill()
    def test_long_observation_gap_rejects_old_bar(self):
        self.run_at('14:40:00');self.assert_no_fill()
    def test_resume_accepts_later_bar_without_rewriting_order_or_double_fill(self):
        order_time=self.state['accounts']['model']['orders'][0]['created_at']
        self.run_at('14:32:10',stopped=True);self.run_at('14:40:00');self.assert_no_fill()
        later=deepcopy(self.quote);later['quotes']['QQQM'].update(bar_start='2026-12-02T14:41:00+00:00',bar_end='2026-12-02T14:42:00+00:00',fetched_at='2026-12-02T14:42:05+00:00')
        for time in['14:40:30','14:41:00','14:41:30']:self.run_at(time,{'quotes':{}})
        self.run_at('14:42:10',later)
        account=self.state['accounts']['model'];self.assertEqual(len(account['trades']),1)
        self.assertEqual(account['orders'][0]['created_at'],order_time)
        self.assertEqual(account['trades'][0]['executed_at'],'2026-12-02T14:42:00+00:00')
        cash=account['cash_usd'];self.run_at('14:42:20',later)
        self.assertEqual(len(account['trades']),1);self.assertEqual(account['cash_usd'],cash)
    def test_regular_observations_still_fill_once_with_same_slippage(self):
        for time in['14:30:30','14:31:00','14:31:30']:self.run_at(time,{'quotes':{}})
        self.run_at('14:32:10')
        self.assertEqual(len(self.state['accounts']['model']['trades']),1)
        self.assertAlmostEqual(self.state['accounts']['model']['trades'][0]['price_usd'],100.05)
        self.assertEqual(self.state['accounts']['hold']['trades'],[])

if __name__=='__main__':unittest.main(verbosity=2)
