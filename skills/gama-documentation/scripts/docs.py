#!/usr/bin/env python3
"""Cross-platform structural checks and image inventory for the GAMA wiki.

python skills/gama-documentation/scripts/docs.py check
python skills/gama-documentation/scripts/docs.py images --out tmp/images.json

No edits or network requests. JSON diagnostics; exits 1 for structural errors,
2 for invalid inputs or operational failure. Warnings never become prose edits.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from docsupport import links, pages, visible

IMAGE_EXT = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.avif', '.bmp', '.tif', '.tiff', '.pdf'}


def local_path(root, url):
    return root / unquote(urlsplit(url).path).replace('\\', '/')


def tracked_files(root):
    run = subprocess.run(['git', '-C', str(root), 'ls-files', '-z'], capture_output=True)
    if run.returncode:
        raise ValueError('Git tracking check requires a Git checkout')
    return set(run.stdout.decode('utf-8').split('\0'))


def scan(root, tracked=False, hashes=False):
    root = Path(root).resolve()  # image paths are compared after resolve(); keep both sides canonical
    documents = list(pages(root))
    existing_files = {p.relative_to(root).as_posix() for p in (root / 'resources').rglob('*') if p.is_file()}
    names = defaultdict(list)
    for page in documents:
        names[page.stem].append(page.relative_to(root).as_posix())
    diagnostics, uses, external = [], defaultdict(list), defaultdict(list)
    tracked_paths = tracked_files(root) if tracked else None

    def report(code, page, line, target, severity='error'):
        diagnostics.append(dict(severity=severity, code=code, page=page, line=line, target=target))

    for name, paths in sorted(names.items()):
        if len(paths) > 1:
            report('ambiguous-wiki-page', paths[0], 1, paths)
    for page in documents:
        rel = page.relative_to(root).as_posix()
        text = page.read_text(encoding='utf-8-sig')
        _, opened = visible(text)
        if opened:
            report('unclosed-code-fence', rel, opened, '')
        for link in links(text):
            url = link.url
            parsed = urlsplit(url)
            use = dict(page=rel, line=link.line, label=link.label)
            if parsed.scheme or parsed.netloc:
                if parsed.scheme.lower() in {'http', 'https'} or parsed.netloc:
                    external[url].append(dict(use, kind=link.kind))
                continue
            if not parsed.path:
                continue  # Anchors require renderer-specific review.
            path = local_path(root, url)
            if link.kind == 'image':
                try:
                    key = path.resolve().relative_to(root).as_posix()
                except ValueError:
                    report('image-outside-repository', rel, link.line, url)
                    continue
                uses[key].append(use)
                if not path.is_file():
                    report('missing-image', rel, link.line, url)
                elif key.startswith('resources/') and key not in existing_files:
                    report('image-path-case-mismatch', rel, link.line, url)
                elif tracked_paths is not None and key not in tracked_paths:
                    report('untracked-image', rel, link.line, key)
                if not link.label.strip():
                    report('empty-image-alt', rel, link.line, url, 'warning')
            elif parsed.path.startswith('resources/'):
                if not path.is_file():
                    report('missing-local-attachment', rel, link.line, url)
                elif path.relative_to(root).as_posix() not in existing_files:
                    report('attachment-path-case-mismatch', rel, link.line, url)
            else:
                name = Path(unquote(parsed.path)).name
                if name.endswith('.md'):
                    name = name[:-3]
                if name not in names:
                    report('missing-wiki-page', rel, link.line, url)
                elif '/' in parsed.path:
                    report('non-flat-wiki-link', rel, link.line, url, 'warning')
    disk = set()
    resources = root / 'resources'
    if resources.is_dir():
        for path in resources.rglob('*'):
            if path.is_file() and path.suffix.lower() in IMAGE_EXT:
                disk.add(path.relative_to(root).as_posix())
    images = [dict(path=key, exists=(root / key).is_file(),
                   tracked=(key in tracked_paths) if tracked_paths is not None else None,
                   uses=uses.get(key, []), orphan=key not in uses)
              for key in sorted(disk | uses.keys())]
    for image in images:
        if image['exists']:
            path = root / image['path']
            image['bytes'] = path.stat().st_size
            if hashes:
                digest = hashlib.sha256()
                with path.open('rb') as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b''):
                        digest.update(block)
                image['sha256'] = digest.hexdigest()
    return dict(pages=len(documents), diagnostics=diagnostics, images=images,
                external=[dict(url=url, uses=locations) for url, locations in sorted(external.items())],
                limitations=['Common Markdown extraction, not a renderer; review unusual or multiline markup.',
                             'URL fragments and source-repository Git refs are not checked by this command.'])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command', choices=['check', 'images'])
    ap.add_argument('--root', type=Path, default=Path('.'))
    ap.add_argument('--out', type=Path)
    ap.add_argument('--tracked', action='store_true', help='also require referenced local images to be in the Git index')
    ap.add_argument('--hash', action='store_true', help='include SHA-256 image identities for review evidence')
    args = ap.parse_args()
    if not args.root.is_dir():
        ap.error('root must be a directory')
    try:
        result = scan(args.root.resolve(), args.tracked, args.hash)
        errors = sum(d['severity'] == 'error' for d in result['diagnostics'])
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(pages=result['pages'], images=len(result['images']),
                              external_urls=len(result['external']), errors=errors,
                              warnings=len(result['diagnostics']) - errors)))
        if args.command == 'check':
            for diagnostic in result['diagnostics']:
                print(json.dumps(diagnostic, ensure_ascii=False))
        elif not args.out:
            print(json.dumps(result['images'], ensure_ascii=False, indent=2))
        return int(args.command == 'check' and errors > 0)
    except (OSError, UnicodeError, ValueError) as exc:
        ap.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    sys.exit(main())
