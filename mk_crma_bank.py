#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني بنك أسئلة CRMA (assets/bank-crma.js) من وحدات الأقسام الثلاثة."""
import json
import os
import importlib

ROOT = os.path.dirname(os.path.abspath(__file__))
MODULES = [(1, 'crma_s1'), (2, 'crma_s2'), (3, 'crma_s3')]
EXTRA_MODULES = ('crma_extra_1', 'crma_extra_2', 'crma_extra_3', 'crma_extra_3b')

SEC_AR = {
    1: 'القسم الأول: أدوار المراجعة الداخلية',
    2: 'القسم الثاني: حوكمة إدارة المخاطر',
    3: 'القسم الثالث: تأكيد إدارة المخاطر',
}
SEC_EN = {
    1: 'Section 1: internal audit roles',
    2: 'Section 2: risk management governance',
    3: 'Section 3: risk management assurance',
}


def collect():
    rows = []
    extra = {}
    for emod in EXTRA_MODULES:
        try:
            mod = importlib.import_module(emod)
        except ImportError:
            continue
        for sec, qs in mod.EXTRA.items():
            extra.setdefault(sec, []).extend(qs)
    for sec, mod in MODULES:
        m = importlib.import_module(mod)
        for q in list(m.MCQS) + list(extra.get(sec, [])):
            ar, en = q['ar'], q['en']
            rows.append({
                'p': sec,
                'd': {'ar': SEC_AR[sec], 'en': SEC_EN[sec]},
                'q': {'ar': ar['q'], 'en': en['q']},
                'o': [{'ar': a, 'en': b} for a, b in zip(ar['opts'], en['opts'])],
                'a': ar['a'],
                'w': {'ar': ar['w'], 'en': en['w']},
            })
    return rows


if __name__ == '__main__':
    rows = collect()
    counts = {}
    for r in rows:
        counts[r['p']] = counts.get(r['p'], 0) + 1
    out = os.path.join(ROOT, 'assets', 'bank-crma.js')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('window.BANK_CRMA = ')
        json.dump(rows, f, ensure_ascii=False)
        f.write(';\nwindow.BANK_CRMA_META = ')
        json.dump({'counts': counts, 'total': len(rows)}, f, ensure_ascii=False)
        f.write(';\n')
    print('bank', len(rows), counts, os.path.getsize(out))
