"""Regenerate the two readable views of the curated TSV. No dependencies or network."""
from pathlib import Path
from html import escape as html
import argparse
import csv

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/PrincipiaMathOrg/collatz-theorem-bridges/blob/main/'
INTRO = """# Ranked theorem catalogue

[Start here](README.md) · [Formal statements](docs/targets.md) · [All audit IDs](data/atlas.tsv) · [Mali searches](docs/search.md) · [Machine-readable list](data/bridges.tsv)

**None of the cited results covers an entire open step as it stands.** Each linked page states exactly what is available and what extra estimate would suffice, including the assumptions inherited from the cited source. “Separate” marks a page with distinct criteria for divergence and cycles. An audit reference can identify an alternative to that route. The link explains the connection.

The order reflects a judgment about what to try first. We favor a direct proof implication, a specific improvement over the previous target and a test capable of disproving the proposed mechanism. We discount extra assumptions, missing uniformity and estimates already refuted on a larger class. These are research priorities. We did not estimate probabilities of success. The earlier atlas ranks are recorded separately.
"""


def read():
    with (ROOT / 'data/bridges.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    for i, row in enumerate(rows, 1):
        assert row['order'] == f'{i:02d}' and row['goal'] in {'Both', 'Divergence', 'Cycles', 'Separate'}
        assert all(v and '|' not in v for v in row.values())
        assert (ROOT / row['detail']).is_file(), row['detail']
    return rows


def markdown(rows):
    out = [INTRO]
    for i, row in enumerate(rows, 1):
        if i in (1, 7, 16):
            out.extend(['## ' + {1: 'First tests', 7: 'Other direct criteria', 16: 'Structure and further extensions'}[i],
                        '', '| Priority and audit | Source and result | Sufficient strengthening |',
                        '|---|---|---|'])
        out.append('| **{order} · [{name}]({detail})**<br>{goal} · {audit} | **{input}**<br>{result} | {needed} |'.format(**row))
    out += ['', 'Each entry is a research draft. The [source ledger](evidence/lean.tsv) identifies specific formal consumers. The [reporting guide](docs/reporting.md) explains how to add a correction or keep the surviving subcase.', '']
    return '\n'.join(out)


def browser(rows):
    source = (ROOT / 'docs/browser-template.html').read_text(encoding='utf-8')
    cards = []
    for row in rows:
        r = {k: html(v) for k, v in row.items()}
        r['href'] = REPO + r['detail']
        cards.append('''<article data-goal="{goal}" data-area="{area}">
<div class="rank">{order}</div>
<div class="body"><div class="eyebrow">{area} <span>·</span> {audit}</div>
<h2><a href="{href}">{name}</a></h2>
<p class="author">{input}</p>
<p>{result}</p>
<div class="next"><b>What would suffice</b><p>{needed}</p></div>
</div>
<div class="meta"><span>{goal}</span><small>{status}</small><a href="{href}">Read argument ↗</a></div>
</article>'''.format(**r))
    options = ''.join('<option>' + html(s) + '</option>' for s in sorted({r['area'] for r in rows}))
    return source.replace('@TOTAL@', str(len(rows))).replace('@AREAS@', options).replace('@CARDS@', '\n'.join(cards))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    rows = read()
    for path, contents in [('catalog.md', markdown(rows)), ('atlas.html', browser(rows))]:
        if args.check:
            if contents != (ROOT / path).read_text(encoding='utf-8'):
                raise SystemExit(f'{path} needs regeneration with python checks/catalog.py')
        else:
            (ROOT / path).write_bytes(contents.encode('utf-8'))
    print(f'Two catalogue views match {len(rows)} entries')


if __name__ == '__main__':
    main()
