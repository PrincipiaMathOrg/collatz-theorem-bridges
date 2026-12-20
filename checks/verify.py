"""Offline catalogue and finite-example checks. Run with Python 3.11+."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import csv
import re
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]


def read_rows(name):
    path = ROOT / name
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t'))
    assert rows and all(None not in r and None not in r.values() for r in rows), name
    return rows


def check_data():
    leads = read_rows('data/bridges.tsv')
    atlas = read_rows('data/atlas.tsv')
    by_key = {a['audit_id']: a for a in atlas}
    assert set(by_key) == {f'{prefix}{i:02d}' for prefix, n in [('S', 72), ('X', 16)]
                          for i in range(1, n + 1)}
    assert len(by_key) == len(atlas)
    for lead in leads:
        assert set(lead['audit'].split()) <= by_key.keys()
    for key, row in by_key.items():
        priorities = [p['order'] for p in leads if key in p['audit'].split()]
        assert (', '.join(priorities) or '—') == row['catalogue_priorities'], key
    queries = read_rows('evidence/mali-queries.tsv')
    for q in queries:
        assert q['mode'] in ('lit local', 'prior') and q['query']
        assert (int(q['shown']) > 0) == bool(q['first_five_ids']), q['query']
    pins = []
    for name in ('evidence/lean.tsv', 'evidence/bsd-digital-sources.csv',
                 'evidence/general-sources.tsv'):
        part = read_rows(name)
        for r in part:
            assert re.fullmatch('[a-f0-9]{64}', r['sha256']), name
            assert (r.get('public_url') or r.get('url')).startswith('https://'), name
        pins.extend(part)
    print(f'{len(leads)} entries, {len(atlas)} audit IDs, {len(queries)} queries, '
          f'{len(pins)} source hash records checked for consistency', flush=True)


def heading_slug(s):
    s = s.strip().lower()
    return ''.join('-' if c == ' ' else c for c in s
                   if c in ' -_' or unicodedata.category(c)[0] in 'LN')


def check_links():
    docs = {p.resolve(): p.read_text(encoding='utf-8') for p in ROOT.rglob('*.md')
            if not set(p.relative_to(ROOT).parts) & {'.git', '.venv', 'node_modules'}}
    anchors = {p: {heading_slug(t) for t in re.findall(r'^#{1,6} +(.+)$', s, re.M)}
               for p, s in docs.items()}
    errors = []
    count = 0
    for doc, content in docs.items():
        for target in re.findall(r'\]\(([^()\s]+)\)', content):
            url = urlsplit(target)
            if url.scheme == 'https':
                continue
            dest = (doc.parent / unquote(url.path)).resolve() if url.path else doc
            if (url.scheme or url.netloc or not dest.is_relative_to(ROOT)
                    or not dest.is_file() or (url.fragment and
                        unquote(url.fragment) not in anchors.get(dest, set()))):
                errors.append(f'{doc.relative_to(ROOT)} → {target}')
            count += 1
    if errors:
        raise SystemExit('Check these Markdown links\n' + '\n'.join(errors))
    print(f'{count} local Markdown links resolved', flush=True)


def main():
    if not __debug__:
        raise SystemExit('Run without -O to keep assertions enabled')
    check_data()
    check_links()
    commands = [p for p in sorted((ROOT / 'checks').glob('*.py')) if p.name != 'verify.py']
    for p in commands:
        args = ['--check'] if p.name == 'catalog.py' else []
        print(f'\n{p.name}', flush=True)
        subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(p), *args],
                       check=True, cwd=ROOT)
    print(f'\nPassed {len(commands)-1} finite controls and catalogue regeneration check.')


if __name__ == '__main__':
    main()
