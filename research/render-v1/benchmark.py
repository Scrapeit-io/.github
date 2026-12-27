"""Reproduce the two controlled API checks. No request runs until --run is given."""
import argparse, csv, datetime, itertools, json, os, time
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError, URLError

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def observed(key, target, mode):
    url = 'https://www.scrapeit.io/assets/research/render-v1/' + target + '.html'
    payload = dict(url=url, jsRendering=mode, proxyType='datacenter', cache={'enabled': False},
                   extractRules={'price':'#price'}, outputFormat=['json'])
    request = Request('https://api.scrapeit.io/api/v1/scrape/web', data=json.dumps(payload).encode(),
                      headers={'x-api-key':key,'Content-Type':'application/json'})
    row = dict(time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
               fixture=target, mode=json.dumps(mode).strip('"'), http='', target_http='', runtime='',
               cache='', charged='', match=0, elapsed_ms=0)
    start = time.monotonic_ns()
    try:
        with build_opener(NoRedirect()).open(request,timeout=100) as response:
            row['http'] = response.status
            result = json.load(response)
    except HTTPError as exc:
        row['http'] = exc.code
        result = {}
    except (TimeoutError, URLError, ValueError):
        result = {}
    row['elapsed_ms'] = round((time.monotonic_ns()-start)/1_000_000)
    data = result.get('data') or {}
    meta = data.get('request_metadata') or {}
    values = (data.get('content') or {}).get('json') or {}
    fields = values.get('extractRules', values) if isinstance(values,dict) else {}
    row.update(target_http=data.get('target_http_status',''), runtime=meta.get('executed_runtime',''),
               cache=meta.get('cache_status',''), charged=(data.get('cost') or {}).get('charged_credits',''))
    row['match'] = int(row['http'] in (200,201) and row['target_http']==200 and isinstance(fields,dict) and fields.get('price')=='EUR 29.90')
    return row

def run(key,path,rounds):
    # Rotate through all six mode orders. Alternate which fixture comes first.
    with Path(path).open('x',newline='',encoding='utf8') as file:
        for i,modes in enumerate(itertools.islice(itertools.permutations([False, True, 'auto']),rounds),1):
            fixtures = ['static','script'] if i%2 else ['script','static']
            for fixture,mode in itertools.product(fixtures,modes):
                row={'round':i, **observed(key,fixture,mode)}
                if not file.tell():
                    writer=csv.DictWriter(file,fieldnames=row.keys())
                    writer.writeheader()
                writer.writerow(row)
                file.flush()
                if row['http'] not in (200,201) or row['charged'] not in (4,30):
                    raise SystemExit('Unexpected status or charge. Partial run saved. Check usage before repeating.')
                time.sleep(1)

if __name__=='__main__':
    args=argparse.ArgumentParser(allow_abbrev=False, description='Live ScrapeIt API test. Uses credits for up to 36 calls.')
    args.add_argument('--run',action='store_true',required=True)
    args.add_argument('--rounds',type=int,choices=range(1,7),default=6)
    args.add_argument('--output',default='observations.csv')
    opt=args.parse_args()
    key = os.getenv('SCRAPEIT_API_KEY', '').strip()
    if not key:
        args.error('Set SCRAPEIT_API_KEY before starting a live run.')
    run(key,opt.output,opt.rounds)
