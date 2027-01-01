#!/usr/bin/env python3
"""Check local Markdown links, anchors ignored; external URLs are not fetched."""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINKS = re.compile(r'(?<!!)\]\((?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')
EXCLUDE = {'dist', '.git', '.venv', '__pycache__', 'node_modules'}

def check(root):
    errors = []
    count = 0
    for file in sorted(root.rglob('*.md')):
        if any(part in EXCLUDE for part in file.relative_to(root).parts):
            continue
        for match in LINKS.finditer(file.read_text(encoding='utf-8')):
            url = unquote(match.group(1) or match.group(2))
            if url.startswith(('#', '/', '//')) or re.match(r'^[a-z][a-z0-9+.-]*:', url, re.I):
                continue
            target = url.split('#', 1)[0].split('?', 1)[0]
            if target and not (file.parent / target).exists():
                errors.append(f'{file.relative_to(root)} -> {url}')
            count += 1
    print(f'Checked {count} relative links; {len(errors)} broken')
    for error in errors:
        print('BROKEN:', error)
    return not errors

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path('.'))
    args = parser.parse_args()
    sys.exit(0 if check(args.root.resolve()) else 1)
