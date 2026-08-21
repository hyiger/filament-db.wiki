#!/usr/bin/env python3
"""Regenerate Table A.4 from the MyTechFun workbook (H-04: auditable aggregation).

The row-level dataset is private (used with permission, not redistributed — D.1),
so this script is the audit trail: given the workbook, it deterministically
reproduces every cell of Table A.4, states the per-cell n the pooled medians
rest on, and recomputes every aggregate within declared test-date cohorts so
generation-sensitive cells are identified rather than silently pooled.

Requires openpyxl. Not part of `make check` (the workbook is private);
run `make check-a4 XLSX=path/to/workbook.xlsx` when the workbook is present.

Modes:
  --emit     print the Table A.4 markdown block (table + generation note)
  --cohorts  print the per-cohort analysis for every cell
  --check    verify the A.4 table block in FDM-Appendices.md matches --emit

Column semantics and validity rules (documented once, applied everywhere):
  * Working set: the Filaments sheet minus vat-photopolymer resins, blank
    spacer rows, CNC-machined reference stock, and service-bureau parts
    (242 rows as of the 2026-07-16 edition).
  * Family statistics additionally exclude service-bureau brands and rows
    whose fiber class has no family row (kevlar, graphene, and GF variants
    with a single specimen and no row of their own).
  * Z:XY is the Layer/Tensile force ratio (dimensionless, D.1).
  * Deformation temperature is the constant-load oven onset column,
    right-censored near 230 °C (D.1).
  * Printed Izod is the digital-pendulum column (the caption's basis).
  * Flexural modulus (30 s) uses the legacy secant column only where it is
    consistent with the 30-second deflection it is defined from
    (598.76/deflection at 1.25 kgf, within 3%); rows retested on the newer
    three-point rig whose secant cell no longer matches their recorded
    deflection are excluded from this cell.
  * Cohorts: 2022–23, 2024, 2025–26 by the per-row test date; rows without
    a date form the "undated" cohort (they skew toward the early rig).
    A cell is flagged generation-sensitive when any cohort with n >= 3
    departs from the pooled median by more than 15%.
"""
import argparse, datetime, statistics, sys
from collections import defaultdict

FAMS = [  # display order = published table order
    'PLA (standard grades)', 'PLA-CF', 'PLA (heat-modified or annealed)',
    'PETG', 'PETG-CF', 'PETG-GF', 'PCTG', 'PET-CF', 'PET-GF',
    'ABS', 'ABS-CF', 'ABS-GF', 'ASA', 'ASA-CF', 'PP-CF / PP-GF',
    'PA (unfilled)', 'PA-CF', 'PA-GF', 'PPA (unfilled)', 'PPA-CF',
    'PC / PC blends', 'PC-CF', 'PPS', 'PPS-CF', 'PSU', 'PPSU', 'PEI',
    'PEKK-CF', 'PVDF', 'PBT-GF', 'COC-CF / COC-GF',
]
COHORTS = ['2022–23', '2024', '2025–26', 'undated']
PROPS = ['zxy', 'dt', 'izod', 'flex']


def load_rows(xlsx):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    return list(wb['Filaments'].iter_rows(min_row=3, values_only=True))


def in_working_set(r):
    base = str(r[3] or '').strip().upper()
    typ = str(r[2] or '').upper()
    prt = str(r[45] or '').upper()
    return base not in ('RESIN', '') and 'CNC' not in typ \
        and 'PCBWAY' not in prt and 'JLC' not in typ


def family(r):
    """A.4 family key, or None when the row carries no family row."""
    brand = str(r[1] or '').upper()
    if 'JLC' in brand or 'PCBWAY' in brand:
        return None  # service-bureau specimens: counted in the working set, out of family stats
    base = str(r[3]).strip().upper()
    fib = str(r[5]).strip().lower()
    if fib in ('kf', 'gr'):
        return None
    if base == 'PLA':
        if r[37] is not None and r[37] >= 100:
            return 'PLA (heat-modified or annealed)'
        return {'cf': 'PLA-CF', 'no': 'PLA (standard grades)'}.get(fib)
    simple = {'PCTG': 'PCTG', 'PSU': 'PSU', 'PPSU': 'PPSU', 'PEI': 'PEI',
              'PEKK': 'PEKK-CF', 'PVDF': 'PVDF', 'PBT': 'PBT-GF',
              'COC': 'COC-CF / COC-GF', 'PP': 'PP-CF / PP-GF'}
    if base in simple:
        return simple[base]
    per_fib = {'PETG': {'no': 'PETG', 'cf': 'PETG-CF', 'gf': 'PETG-GF'},
               'PET': {'cf': 'PET-CF', 'gf': 'PET-GF'},
               'ABS': {'no': 'ABS', 'cf': 'ABS-CF', 'gf': 'ABS-GF'},
               'ASA': {'no': 'ASA', 'cf': 'ASA-CF'},
               'NYLON': {'no': 'PA (unfilled)', 'cf': 'PA-CF', 'gf': 'PA-GF'},
               'PPA': {'no': 'PPA (unfilled)', 'cf': 'PPA-CF'},
               'PC': {'no': 'PC / PC blends', 'cf': 'PC-CF'},
               'PPS': {'no': 'PPS', 'cf': 'PPS-CF'}}
    return per_fib.get(base, {}).get(fib)


def cohort(r):
    d = r[47]
    if isinstance(d, datetime.datetime):
        return '2022–23' if d.year <= 2023 else ('2024' if d.year == 2024 else '2025–26')
    return 'undated'


def flex_valid(r):
    if r[19] is None:
        return False
    if r[21] is not None:  # 1.25 kgf 30 s deflection the secant is defined from
        return abs(float(r[19]) - 598.76 / float(r[21])) / float(r[19]) < 0.03
    return True


def value(r, prop):
    if prop == 'zxy':
        return float(r[8]) if r[8] is not None else None
    if prop == 'dt':
        return float(r[37]) if r[37] is not None else None
    if prop == 'izod':
        return float(r[17]) if r[17] is not None else None
    return float(r[19]) if flex_valid(r) else None


def fmt(x, prop):
    if prop == 'zxy':
        return f'{x:.2f}'
    if prop == 'izod':
        return f'{x:.1f}'
    return f'{round(x)}'


def aggregate(xlsx):
    groups = defaultdict(list)
    for r in load_rows(xlsx):
        if in_working_set(r):
            f = family(r)
            if f:
                groups[f].append(r)
    out = {}
    for fam in FAMS:
        rs = groups[fam]
        row = {'rows': len(rs),
               'products': len({(str(r[1]).strip().upper(), str(r[2]).strip().upper()) for r in rs}),
               'span': sorted({cohort(r) for r in rs}, key=COHORTS.index)}
        for prop in PROPS:
            vals = [v for v in (value(r, prop) for r in rs) if v is not None]
            cell = {'n': len(vals)}
            if vals:
                cell.update(med=statistics.median(vals), lo=min(vals), hi=max(vals))
            coh = {}
            for c in COHORTS:
                cv = [v for v in (value(r, prop) for r in rs if cohort(r) == c) if v is not None]
                if cv:
                    coh[c] = (statistics.median(cv), len(cv))
            cell['cohorts'] = coh
            cell['sensitive'] = bool(vals) and any(
                n >= 3 and abs(m - cell['med']) / abs(cell['med']) > 0.15
                for m, n in coh.values())
            cell['nonbreak'] = prop == 'izod' and bool(vals) and max(vals) > 40
            cell['censored'] = prop == 'dt' and bool(vals) and max(vals) >= 230
            row[prop] = cell
        out[fam] = row
    return out


def emit(agg):
    lines = ['| **Polymer (as the dataset groups it)** | **Rows (products; test era)** | **Z:XY** | **Deformation temperature (°C)** | **Printed Izod (kJ/m<sup>2</sup>)** | **Flexural modulus, 30 s (MPa)** |',
             '| --- | --- | --- | --- | --- | --- |']
    for fam in FAMS:
        row = agg[fam]
        dated = [c for c in row['span'] if c != 'undated']
        if not dated:
            span = 'undated'
        elif len(dated) == 1:
            span = dated[0]
        else:
            span = f"{dated[0].split('–')[0]}–{dated[-1][-2:]}"
        if 'undated' in row['span'] and dated:
            span += ' + und.'
        cells = [f"**{fam}**", f"{row['rows']} ({row['products']}; {span})"]
        for prop in PROPS:
            c = row[prop]
            if not c['n']:
                cells.append('—')
                continue
            s = fmt(c['med'], prop)
            if c['n'] > 1:
                s += f" ({fmt(c['lo'], prop)}–{fmt(c['hi'], prop)})"
            marks = ('' + (' †' if c['censored'] else '') + (' ‡' if c['nonbreak'] else '')
                     + (' ◊' if c['sensitive'] else ''))
            cells.append(s + marks + (f" <sub>n {c['n']}</sub>" if c['n'] != row['rows'] else ''))
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def cohorts_report(agg):
    out = []
    for fam in FAMS:
        for prop in PROPS:
            c = agg[fam][prop]
            if c.get('sensitive'):
                parts = '  '.join(f"{k}: {fmt(m, prop)} (n {n})" for k, (m, n) in c['cohorts'].items())
                out.append(f"{fam} / {prop}: pooled {fmt(c['med'], prop)} | {parts}")
    return '\n'.join(out) if out else 'no generation-sensitive cells'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--xlsx', required=True)
    ap.add_argument('--emit', action='store_true')
    ap.add_argument('--cohorts', action='store_true')
    ap.add_argument('--check', metavar='PAGE', help='verify the table block in PAGE matches --emit')
    args = ap.parse_args()
    agg = aggregate(args.xlsx)
    if args.emit:
        print(emit(agg))
    if args.cohorts:
        print(cohorts_report(agg))
    if args.check:
        want = emit(agg).split('\n')
        have = open(args.check).read().split('\n')
        try:
            i = have.index(want[0])
        except ValueError:
            sys.exit(f'A.4 header row not found in {args.check} — table drifted from the generator')
        bad = [f'  line {i + j + 1}: {have[i + j][:80]!r}\n  expected: {w[:80]!r}'
               for j, w in enumerate(want) if have[i + j] != w]
        if bad:
            sys.exit(f'A.4 drift ({len(bad)} lines):\n' + '\n'.join(bad[:10]))
        print(f'A.4 verified: {len(want)} lines match the workbook regeneration')


if __name__ == '__main__':
    main()
