# -*- coding: utf-8 -*-
"""حزمة PDF واحدة لكل جزء: غلاف + ملفات المواضيع مدموجة."""
import os, sys, json, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'
PARTS = {1: ('الجزء الأول', 'Part 1'), 2: ('الجزء الثاني', 'Part 2'), 3: ('الجزء الثالث', 'Part 3')}

def ad(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def cover(part, topics):
    ar_t, en_t = PARTS[part]
    body = ['<h1><span class="ar">حزمة %s — إتقان CIA</span><span class="en">%s bundle — Itqan CIA</span></h1>' % (ar_t, en_t)]
    body.append('<p class="sub"><span class="ar">كل موضوعات %s في ملف واحد: %s موضوعًا، كل موضوع بشرحه وحالته العملية وأسئلته وملخصه.</span>'
                '<span class="en">Every %s topic in one file: %d topics, each with its explanation, practice case, questions and summary.</span></p>'
                % (ar_t, ad(len(topics)), en_t, len(topics)))
    body.append('<section class="sec"><h2><span class="ar">المحتويات</span><span class="en">Contents</span></h2><ol>')
    for t in topics:
        body.append('<li>%s — <span class="en">%s</span></li>' % (t['ar'], t['en']))
    body.append('</ol></section>')
    body.append('<p class="fine"><span class="ar">إتقان CIA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على منهج CIA الرسمي الصادر عن IIA.</span>'
                '<span class="en">Itqan CIA — prepared by Itqan Network — Accountant: Elsayed Ibrahim. Original content built on the official IIA CIA syllabi.</span></p>')
    html_doc = B.page('%s — إتقان CIA' % ar_t, 'حزمة PDF لموضوعات %s' % en_t, SITE + '/part%d.html' % part, ''.join(body))
    src = os.path.join(ROOT, '_bundle_cover_%d.html' % part)
    open(src, 'w', encoding='utf-8').write(html_doc)
    dst = os.path.join(ROOT, 'pdfs', '_cover_part%d.pdf' % part)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + dst, 'file://' + src],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    os.remove(src)
    return dst

def build(part):
    ts = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'c%d-*.json' % part))):
        d = json.load(open(f, encoding='utf-8'))
        ts.append({'slug': d['slug'], 'ar': d['ar']['title'], 'en': d['en']['title']})
    pdfs = [os.path.join(ROOT, 'pdfs', t['slug'] + '.pdf') for t in ts]
    missing = [p for p in pdfs if not os.path.exists(p)]
    if missing:
        print('missing pdfs', missing)
        return
    cv = cover(part, ts)
    out = os.path.join(ROOT, 'pdfs', 'cia-part%d.pdf' % part)
    subprocess.run(['pdfunite', cv] + pdfs + [out], check=True)
    os.remove(cv)
    print('bundle part%d' % part, len(ts), 'topics', os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    for p in (1, 2, 3):
        build(p)
