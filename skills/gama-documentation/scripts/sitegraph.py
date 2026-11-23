#!/usr/bin/env python3
"""Audit wiki page links from the sidebar and export the page graph.

Examples:
  python skills/gama-documentation/scripts/sitegraph.py --out tmp/sitegraph.json
  python skills/gama-documentation/scripts/sitegraph.py --mermaid-out tmp/sitegraph.mmd --dot-out tmp/sitegraph.dot

Uses only Python's standard library. It does not edit pages or make network requests.
"""
import argparse
from collections import defaultdict, deque
from dataclasses import replace
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

from docsupport import links, pages


def resolve_page(url, names):
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None, None
    path = unquote(parsed.path).replace('\\', '/')
    if path.startswith('resources/'):
        return None, None
    basename = Path(path).name
    if basename.endswith('.md'):
        basename = basename[:-3]
    candidates = names.get(basename, [])
    if len(candidates) == 1:
        return candidates[0], None
    if len(candidates) > 1:
        return None, {'code': 'ambiguous-target', 'url': url, 'candidates': candidates}
    return None, {'code': 'missing-target', 'url': url}


def audit(root, sidebar_name='_Sidebar.md'):
    root = Path(root).resolve()
    sidebar_path = root / sidebar_name
    if not sidebar_path.is_file():
        raise ValueError(f'sidebar not found: {sidebar_name}')
    documents = [p for p in pages(root) if p.name != sidebar_path.name]
    relative = {p: p.relative_to(root).as_posix() for p in documents}
    names = defaultdict(list)
    for path, rel in relative.items():
        names[path.stem].append(rel)

    edges = set()
    diagnostics = []
    for path, source in relative.items():
        text = path.read_text(encoding='utf-8-sig')
        for link in links(text):
            if link.kind != 'link':
                continue
            target, issue = resolve_page(link.url, names)
            if issue:
                issue.update(page=source, line=link.line)
                diagnostics.append(issue)
            elif target:
                edges.add((source, target))

    sidebar_text = sidebar_path.read_text(encoding='utf-8-sig')
    roots, root_issues = set(), []
    # Sidebar hierarchy uses four-space nested list indentation, which the shared
    # page parser correctly treats as code on ordinary pages. Strip it per line here.
    for number, line in enumerate(sidebar_text.splitlines(), 1):
        for link in links(line.lstrip()):
            if link.kind != 'link':
                continue
            link = replace(link, line=number)
            target, issue = resolve_page(link.url, names)
            if target:
                roots.add(target)
            elif issue:
                issue.update(page=sidebar_name, line=link.line)
                root_issues.append(issue)
    diagnostics.extend(root_issues)

    outgoing = defaultdict(set)
    undirected = defaultdict(set)
    for source, target in edges:
        outgoing[source].add(target)
        undirected[source].add(target)
        undirected[target].add(source)

    reachable = set(roots)
    queue = deque(sorted(roots))
    while queue:
        current = queue.popleft()
        for target in outgoing[current]:
            if target not in reachable:
                reachable.add(target)
                queue.append(target)

    components, unseen = [], set(relative.values())
    while unseen:
        start = min(unseen)
        component, pending = set(), [start]
        unseen.remove(start)
        while pending:
            current = pending.pop()
            component.add(current)
            for neighbor in undirected[current]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    pending.append(neighbor)
        components.append(sorted(component))
    components.sort(key=lambda group: (-len(group), group[0]))

    degree = {page: len(outgoing[page]) + len(undirected[page] - outgoing[page]) for page in relative.values()}
    isolated = sorted(page for page, count in degree.items() if count == 0)
    return {
        'pages': sorted(relative.values()),
        'edges': [{'from': source, 'to': target} for source, target in sorted(edges)],
        'sidebar_pages': sorted(roots),
        'reachable_from_sidebar': sorted(reachable),
        'unreachable_from_sidebar': sorted(set(relative.values()) - reachable),
        'isolated_pages': isolated,
        'weakly_connected_components': components,
        'diagnostics': diagnostics,
        'limitations': [
            'Uses common Markdown links and wiki page basenames; it is not a GitHub wiki renderer.',
            'Anchor fragments are ignored; anchors and dynamic navigation require separate review.',
            'Reachability starts from page links in _Sidebar.md and follows directed page links.',
            'Generated pages are included because readers can navigate to them like other wiki pages.'
        ]
    }


def mermaid(report):
    ids = {page: f'p{i}' for i, page in enumerate(report['pages'])}
    lines = ['flowchart LR']
    for page, node in ids.items():
        label = page.replace('"', '#quot;')
        lines.append(f'  {node}["{label}"]')
    for edge in report['edges']:
        lines.append(f"  {ids[edge['from']]} --> {ids[edge['to']]}")
    unreachable = {ids[page] for page in report['unreachable_from_sidebar']}
    if unreachable:
        lines.append('  classDef unreachable fill:#fde8e7,stroke:#a33')
        lines.append('  class ' + ','.join(sorted(unreachable)) + ' unreachable')
    return '\n'.join(lines) + '\n'


def dot(report):
    ids = {page: f'p{i}' for i, page in enumerate(report['pages'])}
    reachable = set(report['reachable_from_sidebar'])
    lines = ['digraph wiki {', '  rankdir=LR;', '  graph [overlap=false];', '  node [shape=box, style=filled, fillcolor="#eaf2f8"];']
    for page, node in ids.items():
        label = page.replace('\\', '\\\\').replace('"', '\\"')
        fill = '#eaf2f8' if page in reachable else '#fde8e7'
        lines.append(f'  {node} [label="{label}", fillcolor="{fill}"];')
    lines.extend(f"  {ids[e['from']]} -> {ids[e['to']]}" for e in report['edges'])
    lines.append('}')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path('.'))
    parser.add_argument('--sidebar', default='_Sidebar.md')
    parser.add_argument('--out', type=Path, help='write the full JSON audit')
    parser.add_argument('--mermaid-out', type=Path, help='write a Mermaid diagram of all pages and links')
    parser.add_argument('--dot-out', type=Path, help='write a Graphviz DOT export')
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error('root must be a directory')
    try:
        report = audit(args.root, args.sidebar)
        for path, content in ((args.out, json.dumps(report, ensure_ascii=False, indent=2) + '\n'),
                              (args.mermaid_out, mermaid(report)), (args.dot_out, dot(report))):
            if path:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding='utf-8')
        print(json.dumps({
            'pages': len(report['pages']),
            'links': len(report['edges']),
            'sidebar_roots': len(report['sidebar_pages']),
            'reachable_from_sidebar': len(report['reachable_from_sidebar']),
            'unreachable_from_sidebar': len(report['unreachable_from_sidebar']),
            'isolated_pages': len(report['isolated_pages']),
            'weakly_connected_components': len(report['weakly_connected_components']),
            'diagnostics': len(report['diagnostics'])
        }))
    except (OSError, UnicodeError, ValueError) as exc:
        parser.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    sys.exit(main())
