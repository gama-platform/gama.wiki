"""Shared, dependency-free Markdown extraction for documentation audits.

Handles common inline/reference Markdown and HTML links, not a full renderer.
Line locations are retained; comments and code examples are excluded.
"""
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re

SKIP = {'.git', '.goose', '.claude', '.agents', '.codex', 'skills', 'tmp', 'node_modules'}


@dataclass(frozen=True)
class Link:
    url: str
    kind: str
    line: int
    label: str = ''


def pages(root):
    for path in sorted(Path(root).rglob('*.md')):
        if path.name in {'AGENTS.md', 'CLAUDE.md'}:
            continue
        if not any(p in SKIP for p in path.relative_to(root).parts[:-1]):
            yield path


def visible(text):
    """Return visible lines and unclosed fence location, preserving line count."""
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m[0].count('\n'), text, flags=re.S)
    result, fence, opened = [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if marker:
            value = marker[1]
            if fence is None:
                fence, opened = value, number
            elif value[0] == fence[0] and len(value) >= len(fence) and not line[marker.end():].strip():
                fence, opened = None, None
            result.append((number, ''))
        elif fence is not None or line.startswith(('    ', '\t')):
            result.append((number, ''))
        else:
            # Match equal-length inline-code delimiters; blank rather than join surrounding text.
            line = re.sub(r'(?<!`)(`+)(?!`)(.*?)\1(?!`)', lambda m: ' ' * len(m[0]), line)
            result.append((number, line))
    return result, opened


def normalized_label(value):
    return ' '.join(value.split()).casefold()


def destination(value, start):
    """Read a Markdown destination, balancing parentheses and backslash escapes."""
    i = start
    while i < len(value) and value[i].isspace():
        i += 1
    if i < len(value) and value[i] == '<':
        end = value.find('>', i + 1)
        return (value[i + 1:end], end + 1) if end >= 0 else ('', i)
    begin, depth = i, 0
    while i < len(value):
        c = value[i]
        if c == '\\' and i + 1 < len(value):
            i += 2
            continue
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                break
            depth -= 1
        elif c.isspace() and depth == 0:
            break
        i += 1
    return re.sub(r'\\([\\()<> ])', r'\1', value[begin:i]), i


class HTMLLinks(HTMLParser):
    def __init__(self, line):
        super().__init__()
        self.line, self.links = line, []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for attr in ('href', 'src', 'poster'):
            if attrs.get(attr):
                kind = 'image' if tag == 'img' or attr == 'poster' else 'link'
                self.links.append(Link(attrs[attr], kind, self.line, attrs.get('alt', '')))


def links(text):
    lines, _ = visible(text)
    definitions = {}
    for _, line in lines:
        m = re.match(r'^ {0,3}\[([^]]+)\]:\s*', line)
        if m:
            definitions.setdefault(normalized_label(m[1]), destination(line, m.end())[0])
    result = []
    for number, line in lines:
        if re.match(r'^ {0,3}\[[^]]+\]:', line):
            continue
        occupied = []
        cursor = 0
        pattern = re.compile(r'(?<!\\)(!?)\[((?:\\.|[^]\\])*)\]')
        while (m := pattern.search(line, cursor)) is not None:
            image, label = bool(m[1]), m[2]
            end = m.end()
            url = ''
            if line[end:end + 1] == '(':
                url, end = destination(line, end + 1)
                close = line.find(')', end)
                end = close + 1 if close >= 0 else end
            elif line[end:end + 1] == '[':
                close = line.find(']', end + 1)
                if close >= 0:
                    key = line[end + 1:close] or label
                    url, end = definitions.get(normalized_label(key), ''), close + 1
            else:
                url = definitions.get(normalized_label(label), '')
            if url:
                result.append(Link(unescape(url), 'image' if image else 'link', number, label))
                occupied.append((m.start(), end))
            cursor = max(end, m.end())
        parser = HTMLLinks(number)
        parser.feed(line)
        result.extend(parser.links)
        # Bare HTTP URLs also cover Markdown autolinks. Avoid duplicate inline destinations.
        for m in re.finditer(r'https?://[^\s<>"\x27`]+', line, re.I):
            if any(a <= m.start() < b for a, b in occupied):
                continue
            value = m[0].rstrip('.,;')
            while value.endswith(')') and value.count(')') > value.count('('):
                value = value[:-1]
            if not any(x.url == unescape(value) and x.line == number for x in parser.links):
                result.append(Link(unescape(value), 'link', number))
    return list(dict.fromkeys(result))
