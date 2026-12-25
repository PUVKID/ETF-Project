import io
from urllib.error import HTTPError
from unittest.mock import patch
import base64,copy,datetime as dt,hashlib,importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('queued',ROOT/'scripts/queued_publication.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
class QueueTests(unittest.TestCase):
 def setUp(self):
  self.config={'repository':'PUVKID/ETF-Project','entries':[{'id':'etf-resume','date':'2026-12-03','not_before':'2026-12-03T09:00:00+09:00'}]};self.calendar={'daily_limit':10,'entries':[{'id':'etf-resume','date':'2026-12-03','slot':1,'repository':'PUVKID/ETF-Project'}]};self.now=dt.datetime.fromisoformat('2026-12-03T09:00:00+09:00')
 def due(self,now=None,state=None):return q.due_entries(self.config,self.calendar,state or {'published':{}},now or self.now)
 def test_before_date_waits(self):self.assertEqual(self.due(self.now-dt.timedelta(seconds=1)),[])
 def test_due_exact_time(self):self.assertEqual(len(self.due()),1)
 def test_retry_is_idempotent(self):self.assertEqual(self.due(state={'published':{'etf-resume':{}}}),[])
 def test_completed_yesterday_does_not_block(self):self.assertEqual(self.due(self.now+dt.timedelta(days=1),{'published':{'etf-resume':{}}}),[])
 def test_expired_changes_require_reallocation(self):
  with self.assertRaises(ValueError):self.due(self.now+dt.timedelta(days=1))
 def test_reject_duplicate_slots(self):
  self.calendar['entries'].append({**self.calendar['entries'][0],'id':'other'})
  with self.assertRaises(ValueError):self.due()
 def test_reject_slot_eleven(self):
  self.calendar['entries'][0]['slot']=11
  with self.assertRaises(ValueError):self.due()
 def test_reject_repository_mismatch(self):
  self.calendar['entries'][0]['repository']='PUVKID/other'
  with self.assertRaises(ValueError):self.due()
 def test_ten_real_slots_maximum(self):
  self.config['entries']=[{**self.config['entries'][0],'id':'item'+str(n)}for n in range(10)];self.calendar['entries']=[{'id':'item'+str(n),'date':'2026-12-03','slot':n+1,'repository':'PUVKID/ETF-Project'}for n in range(10)];self.assertEqual(len(self.due()),10)
 def test_observed_target_is_not_fixed_at_ten(self):
  self.calendar['daily_limit']=138;self.calendar['entries'][0]['slot']=138;self.assertEqual(len(self.due()),1)
 def file_payload(self,before=b'old',after=b'new'):
  return {'files':[{'path':'docs/change.md','before_sha256':q.sha(before)if before is not None else None,'sha256':q.sha(after),'content_base64':base64.b64encode(after).decode()}]}
 def test_changed_file_plan(self):
  with tempfile.TemporaryDirectory()as d:
   root=Path(d);(root/'docs').mkdir();(root/'docs/change.md').write_bytes(b'old');plan=q.plan_files(root,self.file_payload());self.assertEqual(plan[0][1],b'new');self.assertEqual((root/'docs/change.md').read_bytes(),b'old')
 def test_new_file_plan(self):
  with tempfile.TemporaryDirectory()as d:self.assertEqual(len(q.plan_files(Path(d),self.file_payload(None))),1)
 def test_already_present_has_no_commit_material(self):
  with tempfile.TemporaryDirectory()as d:
   root=Path(d);(root/'docs').mkdir();(root/'docs/change.md').write_bytes(b'new');self.assertEqual(q.plan_files(root,self.file_payload()),[])
 def test_concurrent_change_is_preserved(self):
  with tempfile.TemporaryDirectory()as d:
   root=Path(d);(root/'docs').mkdir();(root/'docs/change.md').write_bytes(b'other')
   with self.assertRaises(ValueError):q.plan_files(root,self.file_payload())
   self.assertEqual((root/'docs/change.md').read_bytes(),b'other')
 def test_payload_integrity(self):
  p=self.file_payload(None);p['files'][0]['content_base64']=base64.b64encode(b'wrong').decode()
  with tempfile.TemporaryDirectory()as d:
   with self.assertRaises(ValueError):q.plan_files(Path(d),p)
 def test_forbidden_paths(self):
  for x in ['../outside','/outside','a/../../outside','.git/config','.github/workflows/anything.yml','a\\b','C:/outside','scripts/queued_publication.py']:
   with self.subTest(x=x),self.assertRaises(ValueError):q.safe_path(x)
 def test_timezone_required(self):
  self.config['entries'][0]['not_before']='2026-12-03T09:00:00'
  with self.assertRaises(ValueError):self.due()
 def test_preflight_calls_rust_with_published_and_pending_ids(self):
  self.assertTrue(q.has_unpublished_entries(self.config, {'published': {}}))
  self.assertFalse(q.has_unpublished_entries(self.config, {'published': {'etf-resume': {}}}))
  self.assertFalse(q.has_unpublished_entries({**self.config, 'entries': []}, {'published': {}}))
 def test_invalid_local_state_fails_closed(self):
  with self.assertRaises(ValueError):
   q.has_unpublished_entries(self.config, {'published': ['etf-resume']})
  with self.assertRaises(ValueError):
   q.has_unpublished_entries({**self.config, 'entries': [{'id': None}]}, {'published': {}})
 def test_empty_queue_does_not_read_remote_calendar(self):
  with tempfile.TemporaryDirectory() as directory:
   root = Path(directory)
   (root / '.github').mkdir()
   (root / '.github/publication-queue.json').write_text(json.dumps(self.config), encoding='utf-8')
   (root / '.github/publication-state.json').write_text(json.dumps({'published': {'etf-resume': {}}}), encoding='utf-8')
   with patch.object(q.Path, 'cwd', return_value=root), patch.object(q.argparse.ArgumentParser, 'parse_args', return_value=q.argparse.Namespace(apply=True)), patch.object(q.urllib.request, 'urlopen') as read:
    q.main()
    read.assert_not_called()
 def test_transient_calendar_error_retries_and_returns_fresh_data(self):
  error = HTTPError('https://example.invalid', 503, 'Unavailable', {}, None)
  with patch.object(q.urllib.request, 'urlopen', side_effect=[error, io.BytesIO(json.dumps(self.calendar).encode())]) as read, patch.object(q.time, 'sleep') as sleep:
   self.assertEqual(q.fetch_calendar(), self.calendar)
   self.assertEqual(read.call_count, 2)
   sleep.assert_called_once_with(2)
 def test_calendar_retry_exhaustion_fails_closed(self):
  error = HTTPError('https://example.invalid', 503, 'Unavailable', {}, None)
  with patch.object(q.urllib.request, 'urlopen', side_effect=error) as read, patch.object(q.time, 'sleep') as sleep:
   with self.assertRaises(HTTPError):
    q.fetch_calendar()
   self.assertEqual(read.call_count, 3)
   self.assertEqual([call.args[0] for call in sleep.call_args_list], [2, 4])
 def test_rate_limit_beyond_retry_window_is_not_retried(self):
  header = {'Retry-After': '120'}
  error = HTTPError('https://example.invalid', 429, 'Rate limited', header, None)
  with patch.object(q.urllib.request, 'urlopen', side_effect=error) as read, patch.object(q.time, 'sleep') as sleep:
   with self.assertRaises(HTTPError):
    q.fetch_calendar()
   read.assert_called_once()
   sleep.assert_not_called()
if __name__=='__main__':unittest.main()
