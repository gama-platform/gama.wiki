#!/usr/bin/env python3
"""Portable image, editing, desktop and source-link helpers for the GAMA wiki."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit


def edit(args):
    raw = args.path.read_bytes()
    text = raw.decode('utf-8-sig')
    normalized = text.replace('\r\n', '\n')
    if args.command == 'eol':
        print(json.dumps(dict(crlf=text.count('\r\n'), lf=normalized.count('\n') - text.count('\r\n'),
                              bom=raw.startswith(b'\xef\xbb\xbf'))))
        if args.to:
            encoding = 'utf-8-sig' if raw.startswith(b'\xef\xbb\xbf') else 'utf-8'
            args.path.write_bytes(normalized.replace('\n', '\r\n' if args.to == 'crlf' else '\n').encode(encoding))
        return
    replacement = args.replacement.read_text(encoding='utf-8-sig')
    result, count = re.subn(args.pattern, lambda _: replacement, normalized, flags=re.S)
    if count != args.expected:
        raise ValueError(f'{args.path}: found {count} matches, expected {args.expected}')
    if '\r\n' in text and normalized.count('\n') != text.count('\r\n'):
        raise ValueError('Normalize mixed line endings explicitly with eol before replacing text')
    if not args.dry_run:
        newline = '\r\n' if '\r\n' in text else '\n'
        encoding = 'utf-8-sig' if raw.startswith(b'\xef\xbb\xbf') else 'utf-8'
        args.path.write_bytes(result.replace('\n', newline).encode(encoding))
    print(f'matches={count} dry_run={args.dry_run}')


def image_files(path, pattern):
    if path.is_file():
        return [path]
    if not path.is_dir():
        raise ValueError(f'No file or directory: {path}')
    return sorted(p for p in path.rglob(pattern) if p.is_file())


def images(args):
    from PIL import Image, ImageDraw, ImageOps

    if args.command == 'size':
        for path in image_files(args.path, args.glob):
            with Image.open(path) as image:
                print(json.dumps(dict(path=str(path), width=image.width, height=image.height)))
        return
    with Image.open(args.path) as source:
        image = source.convert('RGB')
    if args.crop:
        x, y, w, h = args.crop
        if min(x, y) < 0 or min(w, h) <= 0 or x + w > image.width or y + h > image.height:
            raise ValueError('Crop must be inside the image')
        image = image.crop((x, y, x + w, y + h))
    draw = ImageDraw.Draw(image)
    for x, y, w, h in args.box:
        draw.rectangle((x, y, x + w, y + h), outline=args.color, width=args.width)
    for x, y, tx, ty in args.arrow:
        from math import atan2, cos, sin, pi

        draw.line((x, y, tx, ty), fill=args.color, width=args.width)
        angle = atan2(ty - y, tx - x)
        length = max(12, args.width * 4)
        draw.polygon([(tx, ty), *[(tx - length * cos(angle + offset), ty - length * sin(angle + offset))
                                    for offset in (-pi / 6, pi / 6)]], fill=args.color)
    if args.scale <= 0:
        raise ValueError('Scale must be positive')
    if args.scale != 1:
        image = image.resize(tuple(max(1, round(d * args.scale)) for d in image.size), Image.Resampling.NEAREST)
    if args.gray:
        image = ImageOps.grayscale(image)
    if args.invert:
        image = ImageOps.invert(image)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out)


def ocr(args):
    from PIL import Image

    def recognize(image):
        from io import BytesIO

        stream = BytesIO()
        image.save(stream, format='PNG')
        run = subprocess.run([args.tesseract, 'stdin', 'stdout', '-l', args.lang, 'tsv'],
                             input=stream.getvalue(), stdout=subprocess.PIPE, check=True, timeout=45)
        from csv import DictReader

        return [row for row in DictReader(run.stdout.decode('utf-8').splitlines(), delimiter='\t')
                if row.get('text', '').strip()]

    if args.scale < 1 or args.tile < 0 or args.band < 0:
        raise ValueError('Scale must be positive and tile/band must be nonnegative')
    for path in image_files(args.path, args.glob):
        with Image.open(path) as source:
            image = source.convert('RGB')
        if args.band:
            image = image.crop((0, 0, image.width, min(args.band, image.height)))
        size = args.tile or max(image.size)
        for y in range(0, image.height, size):
            for x in range(0, image.width, size):
                tile = image.crop((x, y, min(x + size, image.width), min(y + size, image.height)))
                tile = tile.resize((tile.width * args.scale, tile.height * args.scale))
                rows = recognize(tile)
                text = ' '.join(row['text'] for row in rows)
                if args.contains.casefold() not in text.casefold():
                    continue
                if args.pattern and not re.search(args.pattern, text, re.I):
                    continue
                if text:
                    print(json.dumps(dict(path=str(path), x=x, y=y, scale=args.scale, text=text,
                                          words=rows if args.boxes else []), ensure_ascii=False))


def launch(args):
    executable = args.executable.resolve()
    if not executable.is_file():
        raise ValueError(f'Pass the GAMA launcher executable, for example {executable}/Contents/MacOS/Gama')
    options = []
    if args.xms or args.xmx:
        ini = args.ini or executable.with_suffix('.ini')
        lines = ini.read_text(encoding='utf-8-sig').splitlines()
        vm = lines[lines.index('-vmargs') + 1:]
        for prefix, value in (('-Xms', args.xms), ('-Xmx', args.xmx)):
            if value:
                vm = [arg for arg in vm if not arg.startswith(prefix)]
                vm.append(prefix + value)
        options = ['-vmargs', *vm]
    print(subprocess.Popen([str(executable), *options], cwd=executable.parent).pid)


def capture_window(args):
    """Capture a named application window without including the rest of the desktop."""
    from io import BytesIO
    from PIL import Image

    title_query = args.title.casefold()
    if sys.platform == 'win32':
        import ctypes
        from ctypes import wintypes
        from PIL import ImageGrab

        user32 = ctypes.windll.user32
        callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
        user32.EnumWindows.argtypes = [callback_type, wintypes.LPARAM]
        user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
        user32.GetWindowTextW.restype = ctypes.c_int
        user32.IsWindowVisible.argtypes = [wintypes.HWND]
        user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
        windows = []

        def visit(hwnd, _):
            if user32.IsWindowVisible(hwnd):
                text = ctypes.create_unicode_buffer(1024)
                user32.GetWindowTextW(hwnd, text, len(text))
                if title_query in text.value.casefold():
                    windows.append((hwnd, text.value))
            return True

        user32.EnumWindows(callback_type(visit), 0)
        matches = windows
        def capture(window):
            if not args.visible_window:
                return ImageGrab.grab(window=window)
            rect = wintypes.RECT()
            if not user32.GetWindowRect(window, ctypes.byref(rect)):
                raise ValueError('Could not read the selected window bounds')
            return ImageGrab.grab(bbox=(rect.left, rect.top, rect.right, rect.bottom), all_screens=True)
    elif sys.platform == 'darwin':
        try:
            import Quartz
            import AppKit
        except ImportError as error:
            raise ValueError(
                'Install PyObjC (python -m pip install pyobjc-framework-Quartz pyobjc-framework-Cocoa)') from error

        windows = Quartz.CGWindowListCopyWindowInfo(
            Quartz.kCGWindowListOptionOnScreenOnly, Quartz.kCGNullWindowID)
        matches = []
        bounds_by_window = {}
        for item in windows:
            name = item.get(Quartz.kCGWindowName) or ''
            owner = item.get(Quartz.kCGWindowOwnerName) or ''
            if title_query in f'{name} {owner}'.casefold():
                window = item[Quartz.kCGWindowNumber]
                matches.append((window, name or owner))
                bounds_by_window[window] = item[Quartz.kCGWindowBounds]

        def capture(window):
            if args.visible_window:
                bounds = bounds_by_window[window]
                rect = Quartz.CGRectMake(bounds['X'], bounds['Y'], bounds['Width'], bounds['Height'])
                frame = Quartz.CGWindowListCreateImage(
                    rect, Quartz.kCGWindowListOptionOnScreenOnly, Quartz.kCGNullWindowID,
                    Quartz.kCGWindowImageDefault)
                if frame is None:
                    raise ValueError('macOS could not capture this screen region; check Screen Recording permission')
                bitmap = AppKit.NSBitmapImageRep.alloc().initWithCGImage_(frame)
                data = bitmap.representationUsingType_properties_(AppKit.NSPNGFileType, {})
                return Image.open(BytesIO(bytes(data))).convert('RGB')
            frame = Quartz.CGWindowListCreateImage(
                Quartz.CGRectNull, Quartz.kCGWindowListOptionIncludingWindow, window,
                Quartz.kCGWindowImageBoundsIgnoreFraming | Quartz.kCGWindowImageBestResolution)
            if frame is None:
                raise ValueError(
                    'macOS could not capture this window; check Screen Recording permission')
            bitmap = AppKit.NSBitmapImageRep.alloc().initWithCGImage_(frame)
            data = bitmap.representationUsingType_properties_(AppKit.NSPNGFileType, {})
            return Image.open(BytesIO(bytes(data))).convert('RGB')
    elif sys.platform.startswith('linux'):
        if os.environ.get('WAYLAND_DISPLAY'):
            raise ValueError(
                'Direct window capture is unavailable on Wayland; use HCU capture and crop the frame')
        wmctrl = shutil.which('wmctrl')
        if not wmctrl:
            raise ValueError(
                'Install wmctrl and mss for X11 window capture, or use HCU capture and crop the frame')
        result = subprocess.run([wmctrl, '-lG'], capture_output=True, text=True, check=True)
        windows = []
        for line in result.stdout.splitlines():
            fields = line.split(None, 7)
            if len(fields) == 8 and title_query in fields[7].casefold():
                try:
                    window_id = int(fields[0], 16)
                    left, top, width, height = map(int, fields[2:6])
                except ValueError:
                    continue
                windows.append((window_id, fields[7], (left, top, width, height)))
        matches = [(item[0], item[1]) for item in windows]

        def capture(window):
            import mss

            rect = next(item[2] for item in windows if item[0] == window)
            left, top, width, height = rect
            with mss.mss() as screen:
                frame = screen.grab({'left': left, 'top': top, 'width': width, 'height': height})
            return Image.frombytes('RGB', frame.size, frame.bgra, 'raw', 'BGRX')
    else:
        raise ValueError(f'Window capture is not implemented for {sys.platform}')

    if not matches:
        raise ValueError(f'No visible window title contains {args.title!r}')
    if len(matches) > 1 and not args.first:
        choices = ', '.join(repr(title) for _, title in matches)
        raise ValueError(
            f'More than one window matches {args.title!r}: {choices}; refine --title or use --first')
    window, title = matches[0]
    image = capture(window)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out, format='PNG')
    print(json.dumps(dict(title=title, path=str(args.out), width=image.width, height=image.height,
                          capture='visible-window' if args.visible_window else 'native-window'),
                     ensure_ascii=False))


def source_links(args):
    from externallinks import inventory

    if not args.clone.is_dir():
        raise ValueError(f'No source checkout: {args.clone}')

    def git(*command):
        return subprocess.run(['git', '-C', str(args.clone), *command], capture_output=True, text=True)

    if git('rev-parse', '--git-dir').returncode:
        raise ValueError(f'Invalid Git checkout: {args.clone}')
    refs = {}
    issues = 0
    unverified = 0
    for url, uses in sorted(inventory(args.root.resolve()).items()):
        parsed = urlsplit(url)
        parts = unquote(parsed.path).strip('/').split('/')
        if parsed.hostname != 'github.com' or parts[:2] != ['gama-platform', 'gama'] or len(parts) < 5:
            continue
        if parts[2] not in ('blob', 'tree'):
            continue
        for end in range(len(parts) - 1, 3, -1):
            name = '/'.join(parts[3:end])
            if name not in refs:
                candidates = [f'refs/remotes/origin/{name}', f'refs/tags/{name}', f'refs/heads/{name}']
                if re.fullmatch(r'[0-9a-f]{7,40}', name):
                    candidates.append(name)
                refs[name] = next((result.stdout.strip() for ref in candidates
                                   if (result := git('rev-parse', '--verify', '--quiet', ref + '^{commit}')).returncode == 0), None)
            if refs[name]:
                target = '/'.join(parts[end:])
                result = git('cat-file', '-t', f'{refs[name]}:{target}')
                expected = 'tree' if parts[2] == 'tree' else 'blob'
                if result.returncode or result.stdout.strip() != expected:
                    issues += 1
                    print(json.dumps(dict(status='missing-target', url=url, uses=uses)))
                break
        else:
            unverified += 1
            print(json.dumps(dict(status='unavailable-ref', url=url, uses=uses)))
    return 1 if issues else 2 if unverified else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    eol = commands.add_parser('eol')
    eol.add_argument('path', type=Path)
    eol.add_argument('--to', choices=['lf', 'crlf'])
    replace = commands.add_parser('replace')
    replace.add_argument('path', type=Path)
    replace.add_argument('pattern')
    replace.add_argument('replacement', type=Path)
    replace.add_argument('--expected', type=int, default=1)
    replace.add_argument('--dry-run', action='store_true')
    size = commands.add_parser('size')
    size.add_argument('path', type=Path)
    size.add_argument('--glob', default='*.png')
    image = commands.add_parser('image')
    image.add_argument('path', type=Path)
    image.add_argument('out', type=Path)
    image.add_argument('--crop', type=int, nargs=4)
    image.add_argument('--box', type=int, nargs=4, action='append', default=[])
    image.add_argument('--arrow', type=int, nargs=4, action='append', default=[])
    image.add_argument('--color', default='red')
    image.add_argument('--width', type=int, default=6)
    image.add_argument('--scale', type=float, default=1)
    image.add_argument('--gray', action='store_true')
    image.add_argument('--invert', action='store_true')
    read = commands.add_parser('ocr')
    read.add_argument('path', type=Path)
    read.add_argument('--glob', default='*.png')
    read.add_argument('--tile', type=int, default=0)
    read.add_argument('--band', type=int, default=0)
    read.add_argument('--scale', type=int, default=1)
    read.add_argument('--contains', default='')
    read.add_argument('--pattern')
    read.add_argument('--boxes', action='store_true')
    read.add_argument('--tesseract', default='tesseract')
    read.add_argument('--lang', default='eng')
    app = commands.add_parser('launch')
    app.add_argument('executable', type=Path)
    app.add_argument('--ini', type=Path)
    app.add_argument('--xms')
    app.add_argument('--xmx')
    window = commands.add_parser('capture-window', help='capture a named application window to PNG')
    window.add_argument('--title', required=True, help='case-insensitive part of the window title')
    window.add_argument('--out', type=Path, required=True)
    window.add_argument('--first', action='store_true', help='capture the first match when titles are ambiguous')
    window.add_argument('--visible-window', action='store_true',
                        help='capture screen pixels in the window bounds, including visible menus and overlays')
    source = commands.add_parser('source-links')
    source.add_argument('--root', type=Path, default=Path('.'))
    source.add_argument('--clone', type=Path, required=True)
    desktop = commands.add_parser('desktop', help='forward arguments to the native HCU CLI')
    desktop.add_argument('--hcu', default='computer-use')
    desktop.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        if args.command in ('eol', 'replace'):
            edit(args)
        elif args.command in ('size', 'image'):
            images(args)
        elif args.command == 'ocr':
            ocr(args)
        elif args.command == 'launch':
            launch(args)
        elif args.command == 'capture-window':
            capture_window(args)
        elif args.command == 'source-links':
            return source_links(args)
        else:
            binary = shutil.which(args.hcu)
            if not binary:
                raise ValueError('Install the native HCU CLI or pass --hcu /path/to/computer-use')
            return subprocess.run([binary, *(args.arguments or ['--help'])], check=False).returncode
        return 0
    except (ImportError, OSError, ValueError, re.error, subprocess.SubprocessError) as error:
        parser.exit(2, f'{error}\n')


if __name__ == '__main__':
    sys.exit(main())
