#!/usr/bin/env python3
"""Inventory HTTP(S) links and images; optionally check without downloading bodies.

Run from the wiki root:
  python skills/gama-documentation/scripts/externallinks.py --out tmp/external-links.json
  python skills/gama-documentation/scripts/externallinks.py --check --out tmp/external-links.json

Standard library only. JSON records each URL's page, line and usage, and dated
HTTP results. Fragments are retained in the inventory but not verified by HTTP.
Exit 1 means confirmed 404/410; exit 2 means an operational/input error.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request

from docsupport import pages, links


def inventory(root):
    found = defaultdict(list)
    for path in pages(root):
        for link in links(path.read_text(encoding='utf-8-sig')):
            if not link.url.startswith('//') and urllib.parse.urlsplit(link.url).scheme.lower() not in {'http', 'https'}:
                continue
            use = {'page': path.relative_to(root).as_posix(), 'line': link.line, 'kind': link.kind}
            if use not in found[link.url]:
                found[link.url].append(use)
    return found


def probe(url, timeout):
    if url.startswith('//'):
        url = 'https:' + url
    target = urllib.parse.urldefrag(url)[0]
    result = {'checked_at': datetime.now(timezone.utc).isoformat()}
    for method in ('HEAD', 'GET'):
        request = urllib.request.Request(target, method=method, headers={'User-Agent': 'GAMA-wiki-link-checker/1.0'})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                result.update(status='reachable', http_status=response.status,
                              final_url=response.url, content_type=response.headers.get('Content-Type', ''))
            break
        except urllib.error.HTTPError as error:
            code = error.code
            final_url = error.url
            error.close()
            if method == 'HEAD' and code in (403, 405, 500, 501):
                continue
            status = ('broken' if code in (404, 410) else
                      'restricted' if code in (401, 403) else
                      'temporary' if code == 429 or code >= 500 else 'review')
            result.update(status=status, http_status=code, final_url=final_url)
            break
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
            result.update(status='unverified', detail=str(error))
            break
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path('.'))
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--check', action='store_true', help='perform network requests (inventory is offline by default)')
    parser.add_argument('--timeout', type=float, default=10)
    parser.add_argument('--jobs', type=int, default=8, help='maximum concurrent URL checks (default: 8)')
    parser.add_argument('--url', action='append', default=[], help='check only these inventoried URLs; repeat as needed')
    args = parser.parse_args()
    if not args.root.is_dir() or args.timeout <= 0 or args.jobs < 1:
        parser.error('root must be a directory, timeout and jobs must be positive')
    try:
        links = inventory(args.root.resolve())
        unknown = set(args.url) - links.keys()
        if unknown:
            parser.error('requested URLs are not in the inventory: ' + ', '.join(sorted(unknown)))
        cache = {}
        selected_targets = {
            urllib.parse.urldefrag(url)[0]
            for url in links
            if args.check and (not args.url or url in args.url)
        }
        if selected_targets:
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                futures = {pool.submit(probe, target, args.timeout): target for target in selected_targets}
                for future in as_completed(futures):
                    cache[futures[future]] = future.result()
        records = []
        for url, uses in sorted(links.items()):
            target = urllib.parse.urldefrag(url)[0]
            selected = args.check and (not args.url or url in args.url)
            result = dict(cache[target]) if selected else {'status': 'unchecked'}
            if any(use['kind'] == 'image' for use in uses) and result['status'] == 'reachable':
                result['image_content_type'] = ('image' if result.get('content_type', '').lower().startswith('image/') else 'review')
            records.append({'url': url, 'uses': uses, 'check': result})
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({'generated_at': datetime.now(timezone.utc).isoformat(), 'links': records}, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        counts = {status: sum(r['check']['status'] == status for r in records) for status in sorted({r['check']['status'] for r in records})}
        print(json.dumps({'urls': len(records), 'external_images': sum(any(u['kind'] == 'image' for u in r['uses']) for r in records), 'statuses': counts}))
        return 1 if counts.get('broken', 0) else 0
    except (OSError, UnicodeError) as error:
        parser.exit(2, str(error) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
