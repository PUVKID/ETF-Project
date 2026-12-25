"""Publish reviewed changes in allocated daily slots; no AI calls or empty commits."""
from __future__ import annotations
import argparse,base64,datetime as dt,hashlib,json,os,re,subprocess,urllib.request
import email.utils,math,time,urllib.error
from pathlib import Path,PurePosixPath

KST=dt.timezone(dt.timedelta(hours=9))
def sha(d):return hashlib.sha256(d).hexdigest()
def git(*args,input=None):return subprocess.check_output(['git',*args],input=input)
def safe_path(value):
 p=PurePosixPath(value)
 if not value or p.is_absolute() or '..'in p.parts or '\\'in value or ':'in value or value!=p.as_posix() or any(x.lower()=='.git'for x in p.parts):raise ValueError('Unsafe publication path')
 if value.startswith('.github/') or value.startswith('scripts/queued_publication') or value.startswith('tests/test_queued_publication'):raise ValueError('Payload cannot replace publication controls')
 return p
def plan_files(root,payload):
 result=[];seen=set();total=0
 if not 0<len(payload['files'])<=1000:raise ValueError('Invalid payload file count')
 for row in payload['files']:
  name=row['path'];p=safe_path(name)
  if name in seen:raise ValueError('Duplicate payload path')
  seen.add(name);target=root.joinpath(*p.parts)
  if target.is_symlink() or any(x.is_symlink()for x in target.parents if x!=root.parent):raise ValueError('Symlink publication target')
  if not target.resolve().is_relative_to(root.resolve()):raise ValueError('Publication escaped repository')
  d=base64.b64decode(row['content_base64'],validate=True);total+=len(d)
  if len(d)>5*1024**2 or total>50*1024**2 or sha(d)!=row['sha256']:raise ValueError('Payload bytes mismatch or too large')
  current=sha(target.read_bytes())if target.is_file()else None
  if current==row['sha256']:continue
  if current!=row['before_sha256']:raise ValueError('Concurrent change: '+name)
  result.append((target,d))
 return result
def due_entries(config,calendar,state,now):
 if not re.fullmatch(r'PUVKID/[A-Za-z0-9_.-]+',config['repository']):raise ValueError('Unapproved repository')
 if not isinstance(calendar['daily_limit'],int) or not 1<=calendar['daily_limit']<=10000:raise ValueError('Invalid observed daily target')
 ids=set();slots=set();lookup={}
 for x in calendar['entries']:
  key=(x['date'],x['slot'])
  if x['id']in ids or key in slots or not 1<=x['slot']<=calendar['daily_limit']:raise ValueError('Duplicate allocation or invalid slot')
  ids.add(x['id']);slots.add(key);lookup[x['id']]=x
 due=[]
 for x in config['entries']:
  if x['id']in state.get('published',{}):continue
  alloc=lookup.get(x['id'])
  if not alloc or alloc['repository']!=config['repository']or alloc['date']!=x['date']:raise ValueError('Allocation missing or changed')
  when=dt.datetime.fromisoformat(x['not_before'])
  if when.tzinfo is None or when.astimezone(KST).date().isoformat()!=x['date']:raise ValueError('Invalid date/time')
  today=now.astimezone(KST).date().isoformat()
  if x['date']<today:raise ValueError('Expired queue item needs a new daily slot: '+x['id'])
  if now>=when:due.append(x)
 return sorted(due,key=lambda x:lookup[x['id']]['slot'])[:calendar['daily_limit']]
def has_unpublished_entries(config, state):
    published = state.get("published", {})
    if not isinstance(published, dict):
        raise ValueError("Invalid publication state")
    entries = config["entries"]
    if not isinstance(entries, list) or any(
        not isinstance(entry, dict) or not isinstance(entry.get("id"), str) for entry in entries
    ):
        raise ValueError("Invalid publication queue entries")
    completed_ids = "\n".join(json.dumps(item) for item in published)
    queued_ids = "\n".join(json.dumps(entry["id"]) for entry in entries)
    queue_input = f"{completed_ids}\n\n{queued_ids}".encode("utf-8")
    result = subprocess.run(
        [os.environ["PUBLICATION_QUEUE_PREFLIGHT"]],
        input=queue_input, capture_output=True, check=True, timeout=10,
    ).stdout.strip()
    if result not in {b"empty", b"pending"}:
        raise ValueError("Invalid result from local publication queue preflight")
    return result == b"pending"

def fetch_calendar():
    url = "https://raw.githubusercontent.com/PUVKID/PUVKID/main/.github/publication-calendar.json"
    request = urllib.request.Request(url, headers={"User-Agent": "PUVKID-reviewed-publication"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            error.close()
            if error.code not in {429, 502, 503, 504} or attempt == 2:
                raise
            delay = (2, 4)[attempt]
            retry_after = error.headers.get("Retry-After")
            if retry_after:
                try:
                    minimum = int(retry_after)
                except ValueError:
                    try:
                        retry_at = email.utils.parsedate_to_datetime(retry_after)
                        minimum = math.ceil((retry_at - dt.datetime.now(dt.timezone.utc)).total_seconds())
                    except (TypeError, ValueError, OverflowError):
                        raise error from None
                if minimum > 30:
                    raise
                delay = max(delay, minimum)
            print(f"Calendar request returned HTTP {error.code}; retrying in {delay}s.", flush=True)
            time.sleep(delay)

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
 root=Path.cwd().resolve();config=json.loads((root/'.github/publication-queue.json').read_bytes());statepath=root/'.github/publication-state.json';state=json.loads(statepath.read_bytes())if statepath.exists()else {'published':{}}
 if not has_unpublished_entries(config, state):
  print('No unpublished reviewed changes; no calendar request or commit.');return
 calendar=fetch_calendar()
 now=dt.datetime.now(dt.timezone.utc);entries=due_entries(config,calendar,state,now)
 if not entries:print('No due reviewed changes; no commit.');return
 if os.environ.get('GITHUB_REPOSITORY')!=config['repository']:raise ValueError('Repository mismatch')
 if git('status','--porcelain=v1','-z'):raise ValueError('Checkout must be clean')
 for entry in entries:
  if not re.fullmatch('[0-9a-f]{40}',entry['payload_commit']):raise ValueError('Invalid immutable payload commit')
  git('fetch','--no-tags','origin',entry['payload_commit']);raw=git('show',entry['payload_commit']+':bundle.json')
  if sha(raw)!=entry['payload_sha256']:raise ValueError('Pinned payload mismatch')
  payload=json.loads(raw)
  if payload['id']!=entry['id']or payload['repository']!=config['repository']or not re.fullmatch('[0-9a-f]{64}',payload['independent_review_sha256']):raise ValueError('Reviewed payload mismatch')
  plan=plan_files(root,payload)
  if not plan:print('Changes already present; no empty or state-only commit:',entry['id']);continue
  if not args.apply:print('Validated due item without publishing:',entry['id'],len(plan));continue
  head=git('rev-parse','HEAD').decode().strip();remote=git('ls-remote','origin','refs/heads/main').decode().split()[0]
  if head!=remote:raise ValueError('Default branch changed before publication')
  for path,data in plan:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
  state['published'][entry['id']]={'published_at':now.isoformat(),'allocated_date':entry['date'],'payload_commit':entry['payload_commit'],'files':len(plan),'source_parent':head}
  statepath.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');paths=[str(p.relative_to(root))for p,d in plan]+['.github/publication-state.json'];git('add','--',*paths)
  if subprocess.run(['git','diff','--cached','--quiet']).returncode==0:raise ValueError('Refusing empty commit')
  git('-c','user.name=Kwak Yunsuk','-c','user.email=lukeyun@kyonggi.ac.kr','commit','-m',payload['message']);git('push','origin','HEAD:refs/heads/main')
  print('Published real reviewed changes:',entry['id'],len(plan))
if __name__=='__main__':main()
