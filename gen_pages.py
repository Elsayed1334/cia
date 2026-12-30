# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)
AR_D='٠١٢٣٤٥٦٧٨٩'
def ad(n): return ''.join(AR_D[int(c)] for c in str(n))
def published(slug): return os.path.exists(os.path.join(ROOT, slug + '.html'))

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>') % (
            href, esc(ar), esc(en), esc(note_ar), esc(note_en))

def gen_index():
    total = sum(len(s['topics']) for p in PARTS for s in p['sections'])
    pub = sum(1 for p in PARTS for s in p['sections'] for t in s['topics'] if published(t[0]))
    body = []
    body.append('<h1><span class="ar">إتقان CIA — شهادة المراجع الداخلي المعتمد بالعربي</span><span class="en">Itqan CIA — the Certified Internal Auditor credential, explained properly</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لكل موضوع في الأجزاء الثلاثة، حالات عملية بالأرقام، أسئلة بإجابات مشروحة، قواعد القرار، وملخص لكل موضوع، وملف PDF للتحميل. مبني على المنهج الرسمي لامتحان CIA الصادر عن IIA، وليس منقولًا من مواد محمية الحقوق.</span>'
                '<span class="en">Detailed coverage of every topic in the three parts, numeric practice cases, questions with explained answers, decision rules, a summary per topic and a downloadable PDF. Built on the official IIA CIA syllabi; no copyrighted materials reproduced.</span></p>')
    body.append('<div class="chips"><a class="chip" href="part1.html"><span class="ar">ابدأ الجزء الأول</span><span class="en">Start Part 1</span></a>'
                '<a class="chip" href="part2.html"><span class="ar">ابدأ الجزء الثاني</span><span class="en">Start Part 2</span></a>'
                '<a class="chip" href="part3.html"><span class="ar">ابدأ الجزء الثالث</span><span class="en">Start Part 3</span></a>'
                '<a class="chip" href="coverage.html"><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official coverage</span></a>'
                '<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">10-week study plan</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a><a class="chip" href="register.html"><span class="ar">الرسوم والتسجيل</span><span class="en">Fees and registration</span></a><a class="chip" href="formulas.html"><span class="ar">الصيغ والمعادلات</span><span class="en">Formula sheet</span></a><a class="chip" href="glossary.html"><span class="ar">قاموس المصطلحات</span><span class="en">Glossary</span></a><a class="chip" href="cards.html"><span class="ar">بطاقات واختبار سريع</span><span class="en">Flashcards</span></a><a class="chip" href="faq.html"><span class="ar">الأسئلة الشائعة</span><span class="en">FAQ</span></a><a class="chip" href="mock.html"><span class="ar">محاكي بالوقت</span><span class="en">Timed mock</span></a>'
                '<a class="chip" href="cisa.html"><span class="ar">قسم CISA</span><span class="en">CISA section</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الأجزاء الثلاثة</span><span class="en">The three parts</span></h2><div class="grid">')
    for p in PARTS:
        body.append(card('الجزء %d' % p['n'], 'Part %d' % p['n'], 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    if pub >= total:
        _cl = ('<span class="ar">%s موضوعًا في المنهج، وكلها منشورة الآن.</span>'
               '<span class="en">%d topics in the outline, all of them published now.</span>' % (ad(total), total))
    else:
        _cl = ('<span class="ar">%s موضوعًا في المنهج · %s منشور حتى الآن، والباقي بيتنزّل على دفعات.</span>'
               '<span class="en">%d topics in the outline · %d published so far, the rest arriving in batches.</span>' % (ad(total), ad(pub), total, pub))
    body.append('</div><p class="fine">%s</p></section>' % _cl)
    if os.path.exists(os.path.join(ROOT, 'cisa.html')):
        body.append('<section class="sec"><h2><span class="ar">قسم CISA — مراجع نظم المعلومات</span><span class="en">CISA section — information systems auditing</span></h2><div class="grid">')
        body.append(card('قسم CISA', 'CISA section', 'cisa.html',
                         'خمسة مجالات، حالات عملية، بنك أسئلة ومحاكي ١٥٠ سؤالًا',
                         'Five domains, practice cases, a question bank and a 150-question mock'))
        body.append('</div><p class="fine"><span class="ar">CISA شهادة ISACA لمراجعة نظم المعلومات، وقسمها هنا مستقل عن محتوى CIA.</span><span class="en">CISA is ISACA’s information systems auditing credential; its section here is separate from the CIA content.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the answer starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المنهج مشروح ومربوط بالمعيار', 'Every syllabus item explained against the standards'),
        ('التطبيق المهني', 'Professional application', 'كيف تُطبَّق فعليًا داخل المهمة أو الوظيفة', 'How it is applied inside a real engagement'),
        ('حالة عملية موسّعة', 'Practice case', 'سيناريو كامل بالأرقام والقرارات', 'A full scenario with numbers and decisions'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الدارسون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد بإجابات مشروحة', 'Multiple choice with explained answers'),
        ('ملخص وقواعد وPDF', 'Summary, rules, PDF', 'ملخص الفصل وقواعده وملف تحميل', 'Chapter summary, rules and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('''<div class="note"><span class="ar"><b>عن نسخة المنهج والاختبار بالعربية:</b> الموقع مبني على المواصفات التفصيلية الرسمية للاختبار V2.09.2024 (© ٢٠٢٤)، وهي النسخة المعمول بها من ٢٠٢٥. والمعهد ينشر مناهج الأجزاء الثلاثة بالإنجليزية وبالعربية على صفحة المناهج الرسمية، فراجع منها نسخة اللغة التي ستختبر بها ومواعيد سريانها قبل الحجز. تفاصيل الرسوم والمواعيد على <a href="register.html">صفحة الرسوم والتسجيل</a>.</span><span class="en"><b>On the syllabus version and the Arabic exam:</b> this site follows the official Expanded Test Specifications V2.09.2024 (© 2024), in force from 2025. The IIA publishes the syllabus for all three parts in English and in Arabic on its official syllabus page, so check the version for the language you will sit, and its effective dates, before you book. Fees and dates are on the <a href="register.html">fees and registration page</a>.</span></div>''')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>ثلاثة أجزاء، كلها أسئلة اختيار من متعدد على الحاسب، بدون أسئلة مقالية.</li>'
                '<li>الجزء الأول ١٢٥ سؤالًا في ١٥٠ دقيقة، والجزء الثاني ١٠٠ سؤال في ١٢٠ دقيقة، والجزء الثالث ١٠٠ سؤال في ١٢٠ دقيقة.</li>'
                '<li>النجاح ٦٠٠ من ٧٥٠ في كل جزء، والدرجات لا تُجمع بين الأجزاء.</li>'
                '<li>لا توجد نوافذ اختبار محددة: بعد دفع رسم كل جزء لديك ١٨٠ يومًا لحجز الموعد والحضور في مركز Pearson VUE أو عبر الاختبار المراقب عن بُعد.</li></ul></div>'
                '<div class="en"><ul><li>Three parts, all multiple-choice on computer; there are no essay questions.</li>'
                '<li>Part 1 is 125 questions in 150 minutes, Part 2 is 100 questions in 120 minutes, Part 3 is 100 questions in 120 minutes.</li>'
                '<li>The passing score is 600 out of 750 per part; scores do not carry between parts.</li>'
                '<li>There are no fixed testing windows: once a part fee is paid you have 180 days to schedule and sit it at a Pearson VUE centre or online proctored.</li></ul></div>'
                '<p class="fine"><span class="ar">المصدر: منهج CIA الرسمي الصادر عن IIA (النسخة المعدّلة السارية من ٢٠٢٥)، المواءم مع المعايير العالمية للمراجعة الداخلية السارية من يناير ٢٠٢٥.</span>'
                '<span class="en">Source: The IIA CIA exam syllabi, revised version effective 2025, aligned with the Global Internal Audit Standards effective January 2025.</span></p>'
                '<p class="fine"><span class="ar">روابط المصدر الرسمي: <a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">صفحة شهادة CIA على موقع IIA</a> · <a href="https://www.theiia.org/en/certifications/cia/exam-prep-resources/exam-syllabus/" target="_blank" rel="noopener">مناهج الأجزاء الثلاثة</a> · <a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">الرسوم الرسمية</a> · <a href="https://www.theiia.org/globalassets/site/certifications/internal-audit-practitioner/2025-cia-part-1--syllabus.pdf" target="_blank" rel="noopener">منهج الجزء ١ (PDF)</a></span><span class="en">Official sources: <a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">The IIA CIA page</a> · <a href="https://www.theiia.org/en/certifications/cia/exam-prep-resources/exam-syllabus/" target="_blank" rel="noopener">the three part syllabi</a> · <a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">official pricing</a> · <a href="https://www.theiia.org/globalassets/site/certifications/internal-audit-practitioner/2025-cia-part-1--syllabus.pdf" target="_blank" rel="noopener">Part 1 syllabus (PDF)</a></span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">منهجية المحتوى</span><span class="en">How the content is written</span></h2>'
                '<div class="ar"><p>كل موضوع مكتوب من الصفر: الشرح والحالات والأسئلة من تأليفنا، مبنية على بنود المنهج الرسمي وعلى المعايير العالمية للمراجعة الداخلية (GIAS) وعلى المعرفة المهنية المتعارف عليها. لا ننسخ نصوصًا من مواد IIA أو Gleim أو Wiley أو Becker، ولا نعيد نشر أسئلة امتحانات سابقة.</p></div>'
                '<div class="en"><p>Every topic is written from scratch: explanations, cases and questions are ours, built on the official syllabus items, the Global Internal Audit Standards (GIAS) and standard professional knowledge. We do not reproduce text from IIA, Gleim, Wiley or Becker materials, and we do not republish past exam questions.</p></div></section>')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(
        B.page('إتقان CIA — شرح شهادة المراجع الداخلي المعتمد بالعربي', 'شرح مفصّل لكل مواضيع CIA في الأجزاء الثلاثة: حالات عملية، أسئلة مشروحة، قواعد وملخصات وPDF. Free CIA study site.', SITE + '/', ''.join(body)))
    print('index.html')

def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">الجزء %d</span><span class="en">Part %d</span></div>' % (p['n'], p['n']))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[1]), esc(p['en'].split(': ',1)[1])))
    body.append('<p class="sub"><span class="ar">أقسام الجزء بنسبها الرسمية، وكل موضوع بصفحة كاملة فيها شجرة الفهم والأقسام السبعة وأسئلة وPDF.</span><span class="en">The part’s sections with their official weights, each topic on its own page with the understanding tree, the seven sections, questions and a PDF.</span></p>')
    body.append('<p><a class="chip" href="pdfs/cia-part%d.pdf" target="_blank" rel="noopener"><span class="ar">تحميل الجزء كاملًا PDF</span><span class="en">Download the whole part as one PDF</span></a></p>' % p['n'])
    for s in p['sections']:
        body.append('<section class="sec"><h2><span class="ar">%s. %s — %d%%</span><span class="en">%s. %s — %d%%</span></h2>' % (s['k'], esc(s['ar']), s['pct'], s['k'], esc(s['en']), s['pct']))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان CIA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

def gen_plan():
    weeks = [
        ('١', 'الجزء ١ · أ', 'طبيعة المراجعة الداخلية والميثاق وخدمات التأكيد', 'c1-01'),
        ('٢', 'الجزء ١ · أ', 'الاستقلالية والموضوعية والخطوط الثلاثة', 'c1-03'),
        ('٣', 'الجزء ١ · ب', 'النزاهة والموضوعية والعناية المهنية والسرية', 'c1-04'),
        ('٤', 'الجزء ١ · ج', 'الحوكمة والثقافة والمخاطر', 'c1-06'),
        ('٥', 'الجزء ١ · ج د', 'الضوابط الداخلية ومخاطر الغش', 'c1-08'),
        ('٦', 'الجزء ٢ · أ', 'أهداف المهمة وتقييم المخاطر وبرنامج العمل', 'c2-01'),
        ('٧', 'الجزء ٢ · ب', 'الأدلة والتحليلات والنتائج وأوراق العمل', 'c2-04'),
        ('٨', 'الجزء ٢ · ج', 'الإشراف والتواصل', 'c2-08'),
        ('٩', 'الجزء ٣ · أ ب ج', 'العمليات والخطة والجودة', 'c3-01'),
        ('١٠', 'الجزء ٣ · د', 'توصيل النتائج والمتابعة + مراجعة نهائية', 'c3-06'),
    ]
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], esc(w[2]), ('<a href="%s.html">صفحة الموضوع</a>' % w[3]) if published(w[3]) else '—') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">A 10-week study plan</span></h1>',
            '<p class="sub"><span class="ar">الجزء الأول يأخذ خمسة أسابيع لأنه الأكبر وزنًا في الأساسيات، والجزءان الثاني والثالث يقرب من أسبوعين لكل منهما. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">Part 1 takes five weeks because it carries the foundations, and Parts 2 and 3 take about two weeks each. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">النطاق</span><span class="en">Scope</span></th><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th><span class="ar">الرابط</span><span class="en">Link</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % rows,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>الامتحان كله اختيار من متعدد: تدرّب على السرعة، ٧٢ ثانية للسؤال في الجزء الأول و٧٢ في الثاني والثالث.</li>'
            '<li>في الأسبوع العاشر حل امتحانًا كاملًا بالوقت لكل جزء تقدم له.</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answers.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>The exam is all multiple choice: practise speed, about 72 seconds per question.</li>'
            '<li>In week 10 sit a full timed mock for each part you are sitting.</li></ul></div></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة CIA — ١٠ أسابيع', 'A 10-week CIA study plan covering the three parts, week by week.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

def gen_exams():
    body = ['<h1><span class="ar">بنية امتحان CIA والاستعداد له</span><span class="en">The CIA exam: structure and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">ما يقيسه الامتحان، وكيف توزّع وقتك، وكيف تتعامل مع الأسئلة السيناريوية.</span><span class="en">What the exam measures, how to budget time, and how to handle scenario questions.</span></p>',
            '''<div class="note"><span class="ar"><b>عن نسخة المنهج والاختبار بالعربية:</b> هذا الموقع مبني على المواصفات التفصيلية الرسمية للاختبار V2.09.2024 (© ٢٠٢٤)، وهي النسخة المعمول بها من ٢٠٢٥. والمعهد ينشر مناهج الأجزاء الثلاثة بالإنجليزية وبالعربية على صفحة المناهج الرسمية، فراجع منها نسخة اللغة التي ستختبر بها ومواعيد سريانها قبل الحجز. التفاصيل على <a href="register.html">صفحة الرسوم والتسجيل</a>.</span><span class="en"><b>On the syllabus version and the Arabic exam:</b> this site follows the official Expanded Test Specifications V2.09.2024 (© 2024), in force from 2025. The IIA publishes the syllabus for all three parts in English and in Arabic on its official syllabus page, so check the version for the language you will sit, and its effective dates, before you book. Details are on the <a href="register.html">fees and registration page</a>.</span></div>''',
            '<section class="sec"><h2><span class="ar">الشكل الرسمي</span><span class="en">The official format</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الجزء</span><span class="en">Part</span></th><th><span class="ar">الأسئلة</span><span class="en">Questions</span></th><th><span class="ar">الوقت</span><span class="en">Time</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">الأول: أساسيات المراجعة الداخلية</span><span class="en">Part 1: Internal Audit Fundamentals</span></td><td>١٢٥ / 125</td><td><span class="ar">١٥٠ دقيقة</span><span class="en">150 minutes</span></td></tr>'
            '<tr><td><span class="ar">الثاني: تنفيذ مهمة المراجعة</span><span class="en">Part 2: Internal Audit Engagement</span></td><td>١٠٠ / 100</td><td><span class="ar">١٢٠ دقيقة</span><span class="en">120 minutes</span></td></tr>'
            '<tr><td><span class="ar">الثالث: وظيفة المراجعة الداخلية</span><span class="en">Part 3: Internal Audit Function</span></td><td>١٠٠ / 100</td><td><span class="ar">١٢٠ دقيقة</span><span class="en">120 minutes</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">كل الأسئلة اختيار من متعدد، والنجاح ٦٠٠ من ٧٥٠ في كل جزء. المصدر: منهج CIA الرسمي الصادر عن IIA، النسخة المعدّلة السارية من ٢٠٢٥.</span>'
            '<span class="en">All questions are multiple choice, and the passing score is 600 out of 750 per part. Source: The IIA CIA exam syllabi, revised version effective 2025.</span></p>'
            '<p class="fine"><span class="ar">روابط المصدر الرسمي: <a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">صفحة شهادة CIA على موقع IIA</a> · <a href="https://www.theiia.org/en/certifications/cia/exam-prep-resources/exam-syllabus/" target="_blank" rel="noopener">مناهج الأجزاء الثلاثة</a> · <a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">الرسوم الرسمية</a> · <a href="https://www.theiia.org/globalassets/site/certifications/internal-audit-practitioner/2025-cia-part-1--syllabus.pdf" target="_blank" rel="noopener">منهج الجزء ١ (PDF)</a></span><span class="en">Official sources: <a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">The IIA CIA page</a> · <a href="https://www.theiia.org/en/certifications/cia/exam-prep-resources/exam-syllabus/" target="_blank" rel="noopener">the three part syllabi</a> · <a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">official pricing</a> · <a href="https://www.theiia.org/globalassets/site/certifications/internal-audit-practitioner/2025-cia-part-1--syllabus.pdf" target="_blank" rel="noopener">Part 1 syllabus (PDF)</a></span></p></section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>الجزء الأول: ١٢٥ سؤالًا في ١٥٠ دقيقة = ٧٢ ثانية للسؤال.</li>'
            '<li>الجزء الثاني والثالث: ١٠٠ سؤال في ١٢٠ دقيقة = ٧٢ ثانية للسؤال.</li>'
            '<li>أي سؤال ياخد أكثر من دقيقتين يُعلَّم ويُرجع له في الآخر، ولا تترك سؤالًا فارغًا.</li>'
            '<li>الأسئلة السيناريوية تُقرأ من الآخر: المطلوب أولًا، ثم الشرط الاستثنائي (أي عبارة فيها «الأفضل» أو «الأولى» أو «ما عدا»).</li>'
            '<li>في أسئلة «أفضل إجراء» لا تختر الإجراء الصحيح فقط، بل الإجراء الذي يقع داخل دور المراجع الداخلي وحدود معاييره.</li></ul></div>'
            '<div class="en"><ul><li>Part 1: 125 questions in 150 minutes is 72 seconds each.</li>'
            '<li>Parts 2 and 3: 100 questions in 120 minutes is also 72 seconds each.</li>'
            '<li>Flag anything over two minutes and return to it; never leave a blank.</li>'
            '<li>For scenario questions read the requirement first, then the qualifier (“best”, “first”, “except”).</li>'
            '<li>In “best action” questions, choose the action that sits inside the internal auditor’s role and standards, not merely the correct business fix.</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">الامتحانات الكاملة</span><span class="en">Full mock exams</span></h2>'
            '<p><span class="ar">بنك الأسئلة الكامل والامتحانات المحاكية للأجزاء الثلاثة بيتنزّلوا على دفعات بعد ما تخلص صفحات المواضيع، لأن كل امتحان يُبنى من المواضيع المنشورة فعلًا حتى لا يُسأل الدارس في موضوع لم يقرأه.</span>'
            '<span class="en">The full question bank and mock exams for the three parts follow in batches once the topic pages are complete, because each mock is built only from topics already published.</span></p></section>']
    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحان CIA: البنية والاستعداد — إتقان CIA', 'CIA exam format, timing strategy and how to handle scenario questions.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M32 12l14 6v12c0 10-6 18-14 22-8-4-14-12-14-22V18z" fill="#14b8a6"/>'
            '<path d="M25 33l5 5 10-11" fill="none" stroke="#f6b73c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cia.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/part3.html', '/coverage.html', '/plan.html', '/exams.html', '/register.html', '/formulas.html', '/mock.html', '/progress.html', '/glossary.html', '/cards.html', '/faq.html']
    for c in ['cisa.html', 'cisa-d1.html', 'cisa-d2.html', 'cisa-d3.html', 'cisa-d4.html', 'cisa-d5.html', 'cisa-mock.html']:
        if os.path.exists(os.path.join(ROOT, c)):
            urls.append('/' + c)
    for p in PARTS:
        for s in p['sections']:
            for t in s['topics']:
                if published(t[0]): urls.append('/%s.html' % t[0])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' % (SITE, u, '1.0' if u == '/' else '0.8'))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    b404 = ['<h1><span class="ar">الصفحة غير موجودة</span><span class="en">Page not found</span></h1>',
            '<p><a href="index.html"><span class="ar">ارجع للصفحة الرئيسية</span><span class="en">Back to the home page</span></a></p>']
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        B.page('404 — إتقان CIA', 'Page not found', SITE + '/', ''.join(b404)))
    print('misc ok')

if __name__ == '__main__':
    gen_index()
    for p in PARTS: gen_part(p)
    gen_plan(); gen_exams(); gen_misc()
