#!/usr/bin/env python3
"""Build a portable Agent Skill from a Markdown-first repository."""
import argparse
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

MODULES = ('foundations', 'information-design', 'visual-styles', 'visual-representations',
           'motion', 'design-intelligence', 'production', 'quality')
LINK = re.compile(r'(?<!!)\]\(([^)]+)\)')

def build(root: Path, output: Path):
    root = root.resolve()
    entry = root / 'SKILL.md'
    if not entry.is_file():
        raise ValueError('Missing root SKILL.md')
    raw = entry.read_text(encoding='utf-8')
    if not re.match(r'^---\s*\n(?:(?!\n---\s*\n).)*\n---\s*\n', raw, re.S):
        raise ValueError('SKILL.md requires YAML frontmatter')
    if not re.search(r'^name:\s*[a-z][a-z0-9-]*\s*$', raw, re.M) or not re.search(r'^description:\s*\S', raw, re.M):
        raise ValueError('SKILL.md requires name and description')
    with tempfile.TemporaryDirectory() as tmp:
        skill = Path(tmp) / 'presentation-designer'
        refs = skill / 'references'
        refs.mkdir(parents=True)
        for name in MODULES:
            if (root / name).is_dir():
                shutil.copytree(root / name, refs / name, ignore=shutil.ignore_patterns('.DS_Store', '__pycache__', '*.tmp'))
        for name in ('README.md', 'CHANGELOG.md', 'MODULE-INDEX.md'):
            if (root / name).is_file():
                shutil.copy2(root / name, refs / name)
                text = (refs / name).read_text(encoding='utf-8')
                (refs / name).write_text(text.replace('](SKILL.md)', '](../SKILL.md)'), encoding='utf-8', newline='')
        if (root / 'agents' / 'ui_metadata.yaml').is_file():
            (skill / 'agents').mkdir()
            shutil.copy2(root / 'agents' / 'ui_metadata.yaml', skill / 'agents' / 'ui_metadata.yaml')
        # Rewrite only links to source files that moved beneath references/.
        def rewrite(match):
            value = match.group(1)
            dest, sep, anchor = value.partition('#')
            if not dest or re.match(r'^[a-z][a-z0-9+.-]*:', dest, re.I) or dest.startswith('/'):
                return match.group(0)
            if (root / dest).is_file() and (refs / dest).is_file():
                return '](' + 'references/' + value + ')'
            return match.group(0)
        (skill / 'SKILL.md').write_text(LINK.sub(rewrite, raw), encoding='utf-8')
        files = sorted(p for p in skill.rglob('*') if p.is_file())
        if len([p for p in files if p.suffix == '.md']) < 2:
            raise ValueError('No Markdown references found')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.unlink(missing_ok=True)
        with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for file in files:
                info = zipfile.ZipInfo(file.relative_to(skill.parent).as_posix(), (2020, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, file.read_bytes())
        if output.stat().st_size > 25 * 1024 * 1024:
            output.unlink()
            raise ValueError('Skill exceeds 25 MiB limit')
        with zipfile.ZipFile(output) as z:
            if z.testzip():
                raise ValueError('ZIP integrity check failed')
        print(f'Built {output} ({len(files)} files)')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path('.'))
    parser.add_argument('--output', type=Path, default=Path('dist/skill.zip'))
    args = parser.parse_args()
    build(args.root, args.output)
