# -*- coding: utf-8 -*-
"""صفحة المصطلحات عربي/إنجليزي + PDF."""
import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import make_extra as X

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

STYLE = '''<style>
.gsearch{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0 10px}
.gsearch input{flex:1 1 260px;padding:10px 14px;border:1.5px solid var(--line);border-radius:99px;font-size:15px;font-family:inherit}
.gsearch .chip{cursor:pointer}
.gsearch .chip.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.gt{width:100%;border-collapse:collapse;font-size:14.5px}
.gt th,.gt td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top;text-align:right}
html[lang=en] .gt th,html[lang=en] .gt td{text-align:left}
.gt th{background:#f4f7f9;font-weight:800;font-size:13.5px;position:sticky;top:0}
.gt .term{font-weight:800;color:var(--navy);white-space:nowrap}
.gt .en{color:#5b6b7b;white-space:nowrap;font-weight:700}
.gt tr.hide{display:none}
.gcount{color:#7a8794;font-size:13.5px;margin:4px 0 10px}
@media print{.gsearch,.gcount{display:none}.gt tr.hide{display:table-row}}
</style>'''

JS = '''
<script>
(function(){
  var rows=[].slice.call(document.querySelectorAll('.gt tbody tr'));
  var q=document.getElementById('gq'), chips=[].slice.call(document.querySelectorAll('.gchip')), cat='all';
  var cnts=[].slice.call(document.querySelectorAll('.gcount-v'));
  function apply(){
    var s=(q.value||'').trim().toLowerCase(), n=0;
    rows.forEach(function(r){
      var okCat = (cat==='all' || r.getAttribute('data-c')===cat);
      var okTxt = !s || r.textContent.toLowerCase().indexOf(s)>=0;
      var show = okCat && okTxt;
      r.classList.toggle('hide', !show);
      if(show) n++;
    });
    cnts.forEach(function(c){ c.textContent = n; });
  }
  q.addEventListener('input', apply);
  chips.forEach(function(c){ c.addEventListener('click', function(){
    chips.forEach(function(x){ x.classList.remove('on'); });
    c.classList.add('on'); cat=c.getAttribute('data-k'); apply();
  }); });
  apply();
})();
</script>'''

def gen_glossary():
    d = json.load(open(os.path.join(ROOT, 'data', 'glossary.json'), encoding='utf-8'))
    cats = d['cats']; terms = d['terms']
    body = []
    body.append(STYLE)
    body.append('<h1><span class="ar">قاموس مصطلحات CIA</span><span class="en">CIA glossary</span></h1>')
    body.append('<p class="sub"><span class="ar">%d مصطلحًا أساسيًا في المراجعة الداخلية والمخاطر والضوابط والحوكمة، عربي وإنجليزي مع تعريف موجز لكل مصطلح. ابحث بالعربي أو الإنجليزي، أو رشّح بالقسم.</span>'
                '<span class="en">%d core terms in internal auditing, risk, controls and governance, Arabic and English with a short definition of each. Search in either language, or filter by section.</span></p>' % (len(terms), len(terms)))
    body.append('<div class="chips">' + ''.join(
        '<a class="chip" href="#c-%s"><span class="ar">%s</span><span class="en">%s</span></a>' % (c['k'], esc(c['ar']), esc(c['en'])) for c in cats) +
        '<a class="chip" href="pdfs/glossary.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>')
    body.append('<div class="gsearch"><input id="gq" type="search" placeholder="ابحث عن مصطلح… / Search a term…" aria-label="search glossary">'
                + ''.join('<button class="chip gchip%s" type="button" data-k="%s"><span class="ar">%s</span><span class="en">%s</span></button>'
                          % (' on' if i == 0 else '', 'all' if i == 0 else c['k'], 'الكل' if i == 0 else esc(c['ar']), 'All' if i == 0 else esc(c['en']))
                          for i, c in enumerate([{'k': 'all', 'ar': '', 'en': ''}] + cats)) + '</div>')
    body.append('<p class="gcount"><span class="ar">عدد المصطلحات المعروضة: <b class="gcount-v">%d</b></span>'
                '<span class="en">Terms shown: <b class="gcount-v">%d</b></span></p>' % (len(terms), len(terms)))
    for c in cats:
        body.append('<h2 id="c-%s"><span class="ar">%s</span><span class="en">%s</span></h2>' % (c['k'], esc(c['ar']), esc(c['en'])))
        rows = [t for t in terms if t['c'] == c['k']]
        body.append('<div class="tw"><table class="gt" id="gt-%s"><thead><tr>'
                    '<th><span class="ar">المصطلح</span><span class="en">Term</span></th>'
                    '<th><span class="ar">بالإنجليزية</span><span class="en">English</span></th>'
                    '<th><span class="ar">التعريف</span><span class="en">Definition</span></th></tr></thead><tbody>' % c['k'])
        for t in rows:
            body.append('<tr data-c="%s"><td class="term">%s</td><td class="en">%s</td><td><span class="ar">%s</span><span class="en">%s</span></td></tr>'
                        % (c['k'], esc(t['a']), esc(t['e']), esc(t['da']), esc(t['de'])))
        body.append('</tbody></table></div>')
    body.append(JS)
    out = B.page('قاموس مصطلحات CIA عربي وإنجليزي — إتقان CIA',
                 'قاموس مصطلحات المراجعة الداخلية لشهادة CIA: تعريف عربي وإنجليزي لأكثر من ٨٠ مصطلحًا في الحوكمة والمخاطر والضوابط والغش والتقنية.',
                 SITE + '/glossary.html', ''.join(body))
    p = os.path.join(ROOT, 'glossary.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('glossary.html', os.path.getsize(p), 'terms', len(terms))
    X.pdf_from('glossary.html', 'glossary.pdf')

if __name__ == '__main__':
    gen_glossary()
