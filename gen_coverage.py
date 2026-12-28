# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'
IIA = 'https://www.theiia.org/en/certifications/cia/exam-prep-resources/exam-syllabus/'
PDF = {1:'https://www.theiia.org/globalassets/site/certifications/certified-internal-auditor/cia-exam-why-how-and-what-is-changing/cia-part-1-syllabus.pdf',
       2:'https://www.theiia.org/globalassets/site/certifications/certified-internal-auditor/cia-exam-why-how-and-what-is-changing/cia-part-2-syllabus.pdf',
       3:'https://www.theiia.org/globalassets/site/certifications/certified-internal-auditor/cia-exam-why-how-and-what-is-changing/cia-part-3-syllabus.pdf'}
PART_AR = {1:'الجزء الأول: أساسيات المراجعة الداخلية',2:'الجزء الثاني: تنفيذ مهمة المراجعة الداخلية',3:'الجزء الثالث: وظيفة المراجعة الداخلية'}
PART_EN = {1:'Part 1: Internal Audit Fundamentals',2:'Part 2: Internal Audit Engagement',3:'Part 3: Internal Audit Function'}

body = ['<h1><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official syllabus coverage</span></h1>',
 '<p class="sub"><span class="ar">المنهج الرسمي لامتحان CIA الصادر عن معهد المراجعين الداخليين (IIA) في ثلاث نسخ: المواصفات التفصيلية للاختبار V2.09.2024 (© ٢٠٢٤)، وهي النسخة المعمول بها من ٢٠٢٥. لكل جزء أقسام رسمية بأوزانها، وهذا الجدول يعرض كل قسم رسمي باسمه الرسمي ووزنه، ومقابله الموضوعات المنشورة التي تغطيه. كل أقسام المنهج الرسمي الـ١١ لها موضوعات مكتوبة على الموقع.</span>'
 '<span class="en">The official CIA syllabus published by the Institute of Internal Auditors (IIA): the Expanded Test Specifications V2.09.2024 (© 2024), in force from 2025. Each part has official sections with weights; the table lists every official section by its official name and weight next to the published topics covering it. All 11 official sections have written topics on the site.</span></p>']
total = 0
gaps = []
for p in topics.PARTS:
    n = p['n']
    body.append('<section class="sec"><h2><span class="ar">%s</span><span class="en">%s</span></h2><div class="tw"><table class="covtable"><thead><tr>'
                '<th><span class="ar">القسم الرسمي</span><span class="en">Official section</span></th>'
                '<th><span class="ar">الوزن الرسمي</span><span class="en">Official weight</span></th>'
                '<th><span class="ar">موضوعاتنا</span><span class="en">Our topics</span></th></tr></thead><tbody>' % (PART_AR[n], PART_EN[n]))
    for s in p['sections']:
        lis = []
        for slug, ta, te in s['topics']:
            if os.path.exists(os.path.join(ROOT, slug + '.html')):
                lis.append('<li><a href="%s.html">%s<br><span class="en">%s</span></a></li>' % (slug, ta, te)); total += 1
        if not lis: gaps.append('%s.%s' % (p['n'], s['k']))
        cell = '<ul class="cov">%s</ul>' % ''.join(lis) if lis else '<span class="ar">لا يوجد موضوع بعد</span><span class="en">No topic yet</span>'
        body.append('<tr><td><b>%s.</b> %s<br><span class="en">%s. %s</span></td><td>%d%%</td><td>%s</td></tr>' % (s['k'], s['ar'], s['k'], s['en'], s['pct'], cell))
    body.append('</tbody></table></div><p class="fine"><span class="ar">المصدر الرسمي للجزء %d: <a href="%s" target="_blank" rel="noopener">IIA Expanded Test Specifications — %s (PDF)</a>.</span><span class="en">Official source for Part %d: <a href="%s" target="_blank" rel="noopener">IIA Expanded Test Specifications, %s (PDF)</a>.</span></p></section>' % (n, PDF[n], PART_EN[n], n, PDF[n], PART_EN[n]))
body.append('<p class="fine"><span class="ar">إجمالي الموضوعات المنشورة المدرجة: %d. الأقسام الرسمية بدون موضوع: %d من 11%s.</span><span class="en">Total published topics listed: %d. Official sections without a topic: %d of 11%s.</span></p>' % (total, len(gaps), (' (' + '، '.join(gaps) + ')') if gaps else '', total, len(gaps), (' (' + ', '.join(gaps) + ')') if gaps else ''))
body.append('<section class="sec"><h2><span class="ar">المصدر والنسخة</span><span class="en">Source and version</span></h2><p class="fine">'
 '<span class="ar">معهد المراجعين الداخليين — صفحة مناهج CIA: <a href="%s" target="_blank" rel="noopener">theiia.org (CIA exam syllabus)</a>، ومنها تُحمَّل نسخة كل جزء بالعربية والإنجليزية. النسخة المعتمدة هنا: Expanded Test Specifications V2.09.2024. الأسماء الرسمية للأقسام وأوزانها منقولة كما هي، والشرح والأسئلة من تأليفنا.</span>'
 '<span class="en">Institute of Internal Auditors — CIA syllabus page: <a href="%s" target="_blank" rel="noopener">theiia.org</a>, where each part is published in Arabic and English. The version used here is the Expanded Test Specifications V2.09.2024. Official section names and weights are verbatim; the explanations and questions are ours.</span></p></section>' % (IIA, IIA))
open(os.path.join(ROOT,'coverage.html'),'w',encoding='utf-8').write(B.page('تغطية المنهج الرسمي — CIA','Official coverage of the IIA CIA exam syllabus: every official section and weight, and the published topic covering it.', SITE+'/coverage.html', ''.join(body)))
print('coverage.html topics', total)
