#!/usr/bin/env python3
"""Read-only source review dates or HTTP checks. Never update sources or schedule work."""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/cyber-audit/scripts'))
from audit import private_write

REVIEW_DAYS = {'standard': 180, 'draft': 30, 'living': 60, 'tool': 30, 'repository': 30, 'research': 180}


def review_dates(sources, as_of):
    """Check dated semantic review records; baseline or HTTP dates do not count as review."""
    if not isinstance(as_of, dt.date):
        raise ValueError('as_of must be a date')
    results = []
    for source in sources:
        result = {'id': source['id'], 'url': source['url'], 'reviewed_at': source.get('reviewed_at')}
        days = source.get('refresh_days', REVIEW_DAYS.get(source.get('kind'), 60))
        if type(days) is not int or days < 1:
            result.update(status='invalid', reason='refresh_days must be a positive integer')
        elif source.get('reviewed_at') is None:
            result.update(status='unreviewed', reason='No dated semantic review; baseline and HTTP dates are not substitutes')
        else:
            try:
                date_text = source['reviewed_at']
                if not isinstance(date_text, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date_text):
                    raise ValueError('Invalid review date')
                reviewed = dt.date.fromisoformat(date_text)
                age = (as_of-reviewed).days
                if not isinstance(source.get('review_scope'), str) or not source['review_scope'].strip():
                    result.update(status='invalid', reason='A semantic review requires its inspected scope')
                elif age < 0:
                    result.update(status='future-review-date', reason='Review date is later than the evaluation date')
                else:
                    result.update(status='review-due' if age >= days else 'within-window', age_days=age,
                                  refresh_days=days, review_scope=source['review_scope'])
            except (ValueError, TypeError):
                result.update(status='invalid', reason='reviewed_at must be an ISO calendar date')
        results.append(result)
    return {'kind':'source-review-status','as_of':as_of.isoformat(), 'results':results,
            'note':'Internal review intervals only. No network request or content verification; within-window is not a currency guarantee.'}


def check(source):
    result = {'id':source['id'],'url':source['url'],'checked_at':dt.datetime.now(dt.timezone.utc).isoformat()}
    req = urllib.request.Request(source['url'],headers={'User-Agent':'Cybersec-Reference-Check/1.0','Accept':'text/html,application/json,text/plain'})
    try:
        with urllib.request.urlopen(req,timeout=15) as response:
            body = response.read(1024*1024)
            result.update(status='reachable',http_status=response.status,final_url=response.url,
                          sampled_bytes=len(body),sample_sha256=hashlib.sha256(body).hexdigest())
            title = re.search(rb'<title[^>]*>(.*?)</title>',body,re.S|re.I)
            if title:
                result['page_title'] = re.sub(r'\s+',' ',title.group(1).decode('utf-8',errors='replace')).strip()[:200]
    except (urllib.error.URLError,TimeoutError,OSError) as exc:
        result.update(status='not-verified',reason=str(exc)[:200])
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',required=True)
    p.add_argument('--id',action='append',default=[])
    p.add_argument('--offline',action='store_true',help='Check semantic review dates without network access')
    p.add_argument('--as-of',type=dt.date.fromisoformat,help='Evaluation date for offline review status')
    args = p.parse_args()
    if args.as_of and not args.offline: p.error('--as-of requires --offline')
    data = json.loads((ROOT/'skills/cyber-audit/references/sources.json').read_text())['sources']
    unknown = set(args.id)-{s['id'] for s in data}
    if unknown: p.error('Unknown source IDs: '+', '.join(sorted(unknown)))
    if args.id: data = [s for s in data if s['id'] in args.id]
    if args.offline:
        report=review_dates(data,args.as_of or dt.datetime.now(dt.timezone.utc).date())
        private_write(args.out,json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        due=sum(r['status']!='within-window' for r in report['results'])
        print(json.dumps({'checked':len(data),'needs_review':due,'out':args.out,'network_requests':0}))
        return 2 if due else 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check,data))
    report = {'kind':'source-link-check','note':'HTTP reachability only; not a scientific or security validation. No sources updated.','results':results}
    private_write(args.out,json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'checked':len(results),'reachable':sum(r['status']=='reachable' for r in results),'out':args.out}))
    return 2 if any(r['status'] != 'reachable' for r in results) else 0


if __name__ == '__main__':
    raise SystemExit(main())
