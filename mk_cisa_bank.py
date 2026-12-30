#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني بنك أسئلة CISA (assets/bank-cisa.js) من وحدات المجالات."""
import json
import os
import importlib

ROOT = os.path.dirname(os.path.abspath(__file__))
MODULES = [(1, 'cisa_d1'), (2, 'cisa_d2'), (3, 'cisa_d3'), (4, 'cisa_d4'), (5, 'cisa_d5')]


def collect():
    rows = []
    extra = {}
    for emod in ('cisa_extra_12', 'cisa_extra_345', 'cisa_extra_fill'):
        for dom, qs in importlib.import_module(emod).EXTRA.items():
            extra.setdefault(dom, []).extend(qs)
    for dom, mod in MODULES:
        m = importlib.import_module(mod)
        for q in list(m.MCQ) + list(extra.get(dom, [])):
            ar, en = q['ar'], q['en']
            rows.append({
                'p': dom,
                'd': {'ar': DOMAIN_AR[dom], 'en': DOMAIN_EN[dom]},
                'q': {'ar': ar['q'], 'en': en['q']},
                'o': [{'ar': a, 'en': b} for a, b in zip(ar['opts'], en['opts'])],
                'a': ar['a'],
                'w': {'ar': ar['w'], 'en': en['w']},
            })
    return rows


DOMAIN_AR = {
    1: 'المجال الأول: عملية المراجعة',
    2: 'المجال الثاني: الحوكمة والإدارة',
    3: 'المجال الثالث: الاقتناء والتطوير',
    4: 'المجال الرابع: التشغيل والمرونة',
    5: 'المجال الخامس: حماية الأصول',
}
DOMAIN_EN = {
    1: 'Domain 1: the audit process',
    2: 'Domain 2: governance and management',
    3: 'Domain 3: acquisition and development',
    4: 'Domain 4: operations and resilience',
    5: 'Domain 5: protection of assets',
}

if __name__ == '__main__':
    rows = collect()
    counts = {}
    for r in rows:
        counts[r['p']] = counts.get(r['p'], 0) + 1
    out = os.path.join(ROOT, 'assets', 'bank-cisa.js')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('window.BANK_CISA = ')
        json.dump(rows, f, ensure_ascii=False)
        f.write(';\nwindow.BANK_CISA_META = ')
        json.dump({'counts': counts, 'total': len(rows)}, f, ensure_ascii=False)
        f.write(';\n')
    print('bank', len(rows), counts, os.path.getsize(out))
