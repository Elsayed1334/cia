#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني قسم CISA داخل موقع إتقان CIA: صفحة القسم + صفحات المجالات الخمسة."""
import os
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'
ISACA = 'https://www.isaca.org/credentialing/cisa'
ECO = 'https://www.isaca.org/credentialing/cisa/cisa-exam-content-outline'
CERT = 'https://www.isaca.org/credentialing/cisa/get-cisa-certified'


def sec(title_ar, title_en, blocks_ar, blocks_en, sid=None):
    body_ar = ''.join(B.block(b, 'ar') for b in blocks_ar)
    body_en = ''.join(B.block(b, 'en') for b in blocks_en)
    anchor = ' id="%s"' % sid if sid else ''
    return ('<section class="sec"%s><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
            '<div class="ar">%s</div><div class="en">%s</div></section>') % (anchor, title_ar, title_en, body_ar, body_en)


def write(name, title, desc, body):
    html = B.page(title, desc, '%s/%s' % (SITE, name), body)
    out = os.path.join(ROOT, name)
    open(out, 'w', encoding='utf-8').write(html)
    pdfdir = os.path.join(ROOT, 'pdfs')
    os.makedirs(pdfdir, exist_ok=True)
    pdf = os.path.join(pdfdir, name.replace('.html', '.pdf'))
    import subprocess
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + pdf, 'file://' + out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('written', name, len(html), 'pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)


# ---------------------------------------------------------------- hub page
HUB_INTRO_AR = [
    {'type': 'p', 't': 'شهادة CISA (Certified Information Systems Auditor) هي شهادة معهد ISACA لمراجعة نظم المعلومات. موقعها مختلف عن CIA: CIA تغطي المراجعة الداخلية بعمومها، وCISA تغطي مراجعة النظم والرقابة التقنية والأمن والاستمرارية. من يحمل الاثنتين يقدر يقود مهمة مراجعة داخلية ويغطي الجزء التقني منها بنفسه.'},
    {'type': 'p', 't': 'الامتحان ١٥٠ سؤالًا على خمسة مجالات بنسب رسمية: مراجعة النظم ١٨٪، حوكمة وإدارة التقنية ١٨٪، الاقتناء والتطوير والتنفيذ ١٢٪، التشغيل والمرونة ٢٦٪، حماية الأصول ٢٦٪. النسب والمجالات من مخطط المحتوى الرسمي، والمحتوى هنا من تأليفنا.'},
]
HUB_INTRO_EN = [
    {'type': 'p', 't': 'CISA (Certified Information Systems Auditor) is ISACA’s certification for information systems auditing. It sits in a different place from CIA: CIA covers internal audit as a whole, while CISA covers systems audit, IT controls, security and resilience. Someone holding both can lead an internal audit engagement and cover its technical half personally.'},
    {'type': 'p', 't': 'The exam is 150 questions across five domains with official weights: IS auditing process 18%, governance and management of IT 18%, acquisition, development and implementation 12%, operations and business resilience 26%, protection of information assets 26%. The domains and weights come from the official content outline; the explanations here are ours.'},
]

DOMAINS = [
    ('cisa-d1.html', 'المجال الأول: عملية مراجعة نظم المعلومات', 'Domain 1: Information Systems Auditing Process', '١٨٪', '18%',
     'التخطيط والتنفيذ: المعايير وأنواع المراجعات وتخطيط المخاطر والضوابط، ثم إدارة المشروع والعينات والأدلة والتحليلات والتقرير وضمان الجودة.'),
    ('cisa-d2.html', 'المجال الثاني: حوكمة وإدارة تقنية المعلومات', 'Domain 2: Governance and Management of IT', '١٨٪', '18%',
     'القوانين والسياسات والهيكل والاستراتيجية والمعمارية وإدارة المخاطر والخصوصية وحوكمة البيانات، ثم الموارد والموردون والأداء والجودة.'),
    ('cisa-d3.html', 'المجال الثالث: اقتناء نظم المعلومات وتطويرها وتنفيذها', 'Domain 3: Acquisition, Development and Implementation', '١٢٪', '12%',
     'حوكمة المشروع ودراسة الجدوى ومنهجيات التطوير وتصميم الضوابط، ثم جاهزية النظام واختبار التنفيذ وإدارة الإصدارات والهجرة والمراجعة اللاحقة.'),
    ('cisa-d4.html', 'المجال الرابع: تشغيل النظم ومرونة الأعمال', 'Domain 4: Operations and Business Resilience', '٢٦٪', '26%',
     'المكونات والأصول والجدولة والواجهات والتقنية الظلية والتوافر والسعة والحوادث والتغيير والتصحيح والسجلات واتفاقيات الخدمة وقواعد البيانات، ثم تحليل الأثر والنسخ والاستمرارية والتعافي.'),
    ('cisa-d5.html', 'المجال الخامس: حماية أصول المعلومات', 'Domain 5: Protection of Information Assets', '٢٦٪', '26%',
     'أطر الأمن والضوابط المادية وإدارة الهوية والوصول وأمن الشبكات والأطراف والتصفية والتشفير والبنية التحتية للمفاتيح والسحابة والأجهزة المحمولة، ثم التوعية وأساليب الهجوم وأدوات الاختبار.'),
]


def hub():
    body = []
    body.append('<div class="crumb"><span class="ar">إتقان CIA › CISA</span><span class="en">Itqan CIA › CISA</span></div>')
    body.append('<h1><span class="ar">CISA — مراجع نظم المعلومات المعتمد</span><span class="en">CISA — Certified Information Systems Auditor</span></h1>')
    body.append('<p class="sub"><span class="ar">قسم كامل داخل موقع إتقان CIA: شرح المجالات الخمسة بالعربي، أشجار فهم، حالات عملية بتفكير المراجع، مصطلحات، بنك أسئلة وامتحان محاكي ١٥٠ سؤالًا.</span>'
                '<span class="en">A full section inside Itqan CIA: the five domains explained, concept trees, practice cases with the auditor’s reasoning, key terms, a question bank and a 150-question mock exam.</span></p>')
    body.append('<div class="chips">' + ''.join(
        '<a class="chip" href="#d%d"><span class="ar">المجال %s</span><span class="en">Domain %d</span></a>' % (i, ['الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس'][i - 1], i)
        for i in range(1, 6)) +
        '<a class="chip" href="cisa-mock.html"><span class="ar">امتحان محاكي</span><span class="en">Mock exam</span></a>'
        '<a class="chip" href="' + ECO + '" target="_blank" rel="noopener"><span class="ar">المخطط الرسمي</span><span class="en">Official outline</span></a></div>')

    body.append(sec('ما هي CISA ولمن تصلح', 'What CISA is and who it suits', HUB_INTRO_AR, HUB_INTRO_EN))
    body.append(sec('المجالات الخمسة وأوزانها', 'The five domains and their weights', [
        {'type': 'p', 't': 'الأوزان من مخطط المحتوى الرسمي الصادر عن ISACA، ومجموعها ١٠٠٪. اضغط على أي مجال تفتح صفحته كاملة.'},
        {'type': 'table', 'title': 'المجالات', 'head': ['المجال', 'الوزن', 'ما يغطيه'],
         'rows': [[d[1], d[3], d[5]] for d in DOMAINS]},
        {'type': 'note', 't': 'الأرقام من المخطط الرسمي: %s — الشرح والترتيب هنا من تأليفنا.' % ECO},
    ], [
        {'type': 'p', 't': 'The weights come from ISACA’s official content outline and add up to 100%. Selecting a domain opens its full page.'},
        {'type': 'table', 'title': 'The domains', 'head': ['Domain', 'Weight', 'What it covers'],
         'rows': [[d[2], d[4], d[5]] for d in DOMAINS]},
        {'type': 'note', 't': 'Figures from the official outline: %s — the explanations and ordering here are ours.' % ECO},
    ]))

    cards = ''.join('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
                    '<span><span class="ar">الوزن %s</span><span class="en">Weight %s</span></span></a>' % (d[0], d[1], d[2], d[3], d[4])
                    for d in DOMAINS)
    body.append('<section class="sec" id="d1"><h2><span class="ar">ادخل على المجالات</span><span class="en">Open a domain</span></h2><div class="grid">%s</div></section>' % cards)

    body.append(sec('متطلبات الشهادة', 'Certification requirements', [
        {'type': 'ul', 'items': [
            'تنجح في الامتحان (١٥٠ سؤالًا على المجالات الخمسة).',
            'خبرة عملية خمس سنوات أو أكثر في مراجعة نظم المعلومات أو الرقابة أو الأمن.',
            'تُقدَّم شهادة الخبرة من مديرك أو المشرف عليك، ويُوثَّق كل بند منها.',
            'تُقدَّم طلب الاعتماد خلال خمس سنوات من تاريخ النجاح، مع رسم معالجة لمرة واحدة قدره ٥٠ دولارًا.',
            'الشهادة تحتاج صيانة سنوية حسب سياسة ISACA، تُقرأ شروطها من موقعها الرسمي.']},
        {'type': 'note', 't': 'الشروط أعلاه من صفحة الاعتماد الرسمية لدى ISACA: %s — وتُقرأ دائمًا من الموقع لأنه قد يتغير.' % CERT},
    ], [
        {'type': 'ul', 'items': [
            'Pass the exam (150 questions across the five domains).',
            'Five or more years of professional information systems auditing, control or security experience.',
            'Experience is verified by your supervisor or manager, item by item.',
            'Apply within five years of passing the exam, with a one-time US$50 application processing fee.',
            'The credential is maintained annually under ISACA’s policy; read the terms on its official site.']},
        {'type': 'note', 't': 'The conditions above come from ISACA’s official certification page: %s — always read them there, as they can change.' % CERT},
    ]))

    body.append(sec('التسجيل والامتحان', 'Registration and sitting the exam', [
        {'type': 'p', 't': 'التسجيل كله عبر ISACA: تنشئ حسابًا، تدفع رسم الامتحان (يختلف بحسب عضوية ISACA وتوقيت التسجيل)، ثم تحجز موعدًا في مركز اختبار أو عبر المراقبة عن بعد حسب المتاح في بلدك. مدة الامتحان ودرجة النجاح تُقرأ من صفحة الامتحان الرسمية، لأنها تُحدَّث.'},
        {'type': 'ul', 'items': [
            'صفحة الشهادة والامتحان: ' + ISACA,
            'مخطط المحتوى الرسمي (المجالات والبنود): ' + ECO,
            'متطلبات الاعتماد بعد النجاح: ' + CERT]},
        {'type': 'note', 't': 'قاعدة: لا تعتمد على رقم رسوم أو موعد من أي مصدر غير ISACA نفسها؛ الرسوم والمواعيد تتغير كل سنة.'},
    ], [
        {'type': 'p', 't': 'Registration runs through ISACA: create an account, pay the exam fee (it differs by ISACA membership and registration timing), then book a seat at a test centre or through remote proctoring where available. The exam duration and passing score are read from the official exam page because they are updated.'},
        {'type': 'ul', 'items': [
            'Certification and exam page: ' + ISACA,
            'Official content outline (domains and tasks): ' + ECO,
            'Certification requirements after passing: ' + CERT]},
        {'type': 'note', 't': 'Rule: never take a fee or a date from a source other than ISACA itself; fees and windows change every year.'},
    ]))

    body.append(sec('علاقة CISA بـCIA والمسار بينهما', 'How CISA relates to CIA, and the path between them', [
        {'type': 'p', 't': 'CIA من معهد المراجعين الداخليين (IIA) وتغطي وظيفة المراجعة الداخلية: الأساسيات، وتنفيذ المهمة، وإدارة الوظيفة. وCISA من ISACA وتغطي النظم: كيف تُراجع، وكيف تُحكم الرقابة التقنية، وكيف تُحمى الأصول. التداخل في مجال واحد تقريبًا: عملية المراجعة والتخطيط والأدلة والتقرير.'},
        {'type': 'table', 'title': 'أين يتقابلان وأين يفترقان', 'head': ['الموضوع', 'CIA', 'CISA'],
         'rows': [['عملية المراجعة', 'الجزء الثاني بالكامل', 'المجال الأول'],
                  ['الحوكمة والمخاطر', 'الجزء الأول (٣٠٪)', 'المجال الثاني'],
                  ['الرقابة الداخلية', 'الجزء الأول والثاني', 'المجال الثاني والرابع'],
                  ['الغش', 'الجزء الأول (١٥٪)', 'يظهر داخل المجالات كحالات'],
                  ['التقنية والأمن', 'جزء من الجزء الثالث', 'المجالان الرابع والخامس (٥٢٪)']]},
        {'type': 'p', 't': 'المسار العملي: من يحمل CIA ويشتغل على نظم المعلومات يبدأ من المجال الأول في CISA لأنه يعرفه بالفعل من الجزء الثاني، ثم يستثمر الوقت في المجالين الرابع والخامس لأنهما ٥٢٪ من الامتحان. والعكس: حامل CISA الذي يريد المراجعة الداخلية يبدأ من الجزء الأول والثاني في CIA.'},
        {'type': 'note', 't': 'الجزء الأول والثاني والثالث في CIA لها صفحاتها داخل الموقع؛ هذا القسم يغطي CISA فقط ولا يغيّر محتوى CIA.'},
    ], [
        {'type': 'p', 't': 'CIA belongs to the Institute of Internal Auditors (IIA) and covers the internal audit function: fundamentals, engagement execution, and running the function. CISA belongs to ISACA and covers systems: how to audit them, how to judge IT control, and how to protect assets. The overlap is roughly one domain: the audit process, planning, evidence and reporting.'},
        {'type': 'table', 'title': 'Where they meet and where they part', 'head': ['Subject', 'CIA', 'CISA'],
         'rows': [['Audit process', 'The whole of Part 2', 'Domain 1'],
                  ['Governance and risk', 'Part 1 (30%)', 'Domain 2'],
                  ['Internal control', 'Parts 1 and 2', 'Domains 2 and 4'],
                  ['Fraud', 'Part 1 (15%)', 'Appears inside the domains as cases'],
                  ['Technology and security', 'Part of Part 3', 'Domains 4 and 5 (52%)']]},
        {'type': 'p', 't': 'The practical path: a CIA holder working on information systems starts from CISA Domain 1, which they already know from CIA Part 2, then invests time in Domains 4 and 5 because together they are 52% of the exam. The reverse: a CISA holder moving into internal audit starts from CIA Parts 1 and 2.'},
        {'type': 'note', 't': 'CIA Parts 1, 2 and 3 have their own pages on this site; this section covers CISA only and changes no CIA content.'},
    ]))

    write('cisa.html', 'CISA — مراجع نظم المعلومات المعتمد | إتقان CIA',
          'قسم CISA داخل إتقان CIA: المجالات الخمسة بشرح عربي كامل، أشجار فهم، حالات عملية، مصطلحات، بنك أسئلة وامتحان محاكي ١٥٠ سؤالًا، ومتطلبات الشهادة والتسجيل من ISACA.',
          ''.join(body))


def qblock(q, lang):
    if lang == 'ar':
        opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], B.esc(o)) for k, o in enumerate(q['opts']))
        return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div></div></details>'
                % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))
    opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], B.esc(o)) for k, o in enumerate(q['opts']))
    return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
            '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
            '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div></div></details>'
            % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))


def domain(slug, crumb_ar, crumb_en, t_ar, t_en, sub_ar, sub_en, tree_ar, tree_en,
           sections, summary_ar, summary_en, mcqs, weight_ar, weight_en, prev=None, nxt=None):
    body = []
    body.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (crumb_ar, crumb_en))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (t_ar, t_en))
    body.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (sub_ar, sub_en))
    chips = ''.join('<a class="chip" href="#s%d"><span class="ar">%s</span><span class="en">%s</span></a>' % (i, s[0], s[1])
                    for i, s in enumerate(sections, 1))
    chips += ('<a class="chip" href="#q"><span class="ar">أسئلة</span><span class="en">Questions</span></a>'
              '<a class="chip" href="cisa.html"><span class="ar">قسم CISA</span><span class="en">CISA section</span></a>'
              '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a>' % slug.replace('.html', ''))
    body.append('<div class="chips">%s</div>' % chips)
    body.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    B.block({'type': 'tree', 'items': tree_ar}, 'ar'),
                    B.block({'type': 'tree', 'items': tree_en}, 'en')))
    for i, s in enumerate(sections, 1):
        body.append(sec(s[0], s[1], s[2], s[3], sid='s%d' % i))
    body.append(sec('ملخص المجال', 'Domain summary',
                    [{'type': 'ul', 'items': summary_ar}], [{'type': 'ul', 'items': summary_en}]))
    qa = []
    for j, q in enumerate(mcqs, 1):
        q['ar']['_n'] = j
        q['en']['_n'] = j
        qa.append((qblock(q['ar'], 'ar'), qblock(q['en'], 'en')))
    body.append('<section class="sec" id="q"><h2><span class="ar">أسئلة المجال (%s)</span><span class="en">Domain questions (%s)</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    weight_ar, weight_en, ''.join(a for a, _ in qa), ''.join(b for _, b in qa)))
    nav = []
    if prev:
        nav.append('<a class="chip" href="%s"><span class="ar">المجال السابق</span><span class="en">Previous domain</span></a>' % prev)
    if nxt:
        nav.append('<a class="chip" href="%s"><span class="ar">المجال التالي</span><span class="en">Next domain</span></a>' % nxt)
    nav.append('<a class="chip" href="cisa.html"><span class="ar">كل المجالات</span><span class="en">All domains</span></a>')
    body.append('<div class="chips" style="margin-top:18px">%s</div>' % ''.join(nav))
    write(slug, '%s | إتقان CIA' % t_ar, sub_ar, ''.join(body))


def d1():
    import cisa_d1 as D
    domain('cisa-d1.html', 'إتقان CIA › CISA › المجال الأول', 'Itqan CIA › CISA › Domain 1',
           'المجال الأول: عملية مراجعة نظم المعلومات',
           'Domain 1: Information Systems Auditing Process',
           'التخطيط (المعايير، أنواع المراجعات، التخطيط القائم على المخاطر، الضوابط) والتنفيذ (إدارة المشروع، الاختبار والعينات، الأدلة، التحليلات، التقرير، ضمان الجودة).',
           'Planning (standards, types of review, risk-based planning, controls) and execution (project management, testing and sampling, evidence, analytics, reporting, quality assurance).',
           D.TREE_AR, D.TREE_EN, D.SECTIONS, D.SUMMARY_AR, D.SUMMARY_EN, D.MCQ,
           '١٨٪', '18%', None, 'cisa-d2.html')


def d2():
    import cisa_d2 as D
    domain('cisa-d2.html', 'إتقان CIA › CISA › المجال الثاني', 'Itqan CIA › CISA › Domain 2',
           'المجال الثاني: حوكمة وإدارة تقنية المعلومات',
           'Domain 2: Governance and Management of IT',
           'القوانين والسياسات والهيكل والاستراتيجية والمعمارية ومخاطر المؤسسة والخصوصية وحوكمة البيانات، ثم الموارد والموردون وقياس الأداء وجودة التقنية.',
           'Laws and policies, structure and strategy, architecture, enterprise risk, privacy and data governance, then resources, vendors, performance measurement and IT quality.',
           D.TREE_AR, D.TREE_EN, D.SECTIONS, D.SUMMARY_AR, D.SUMMARY_EN, D.MCQ,
           '١٨٪', '18%', 'cisa-d1.html', 'cisa-d3.html')


def d3():
    import cisa_d3 as D
    domain('cisa-d3.html', 'إتقان CIA › CISA › المجال الثالث', 'Itqan CIA › CISA › Domain 3',
           'المجال الثالث: اقتناء نظم المعلومات وتطويرها وتنفيذها',
           'Domain 3: Information Systems Acquisition, Development and Implementation',
           'حوكمة المشروع ودراسة الجدوى ومنهجيات التطوير وتصميم الضوابط، ثم جاهزية النظام والاختبار والإصدار والهجرة ومراجعة ما بعد التنفيذ.',
           'Project governance, feasibility, development methodologies and control design, then readiness and testing, release, migration and the post-implementation review.',
           D.TREE_AR, D.TREE_EN, D.SECTIONS, D.SUMMARY_AR, D.SUMMARY_EN, D.MCQ,
           '١٢٪', '12%', 'cisa-d2.html', 'cisa-d4.html')


def d4():
    import cisa_d4 as D
    domain('cisa-d4.html', 'إتقان CIA › CISA › المجال الرابع', 'Itqan CIA › CISA › Domain 4',
           'المجال الرابع: تشغيل نظم المعلومات ومرونة الأعمال',
           'Domain 4: Information Systems Operations and Business Resilience',
           'المكونات والأصول والجدولة والواجهات والتقنية الظلية والتوافر والسعة والحوادث والتغيير والتصحيح والسجلات واتفاقيات الخدمة وقواعد البيانات، ثم تحليل الأثر والنسخ والاستمرارية والتعافي.',
           'Components, assets, scheduling, interfaces, shadow IT, availability and capacity, incidents, change and patch, logs, service levels and databases, then impact analysis, backup, continuity and recovery.',
           D.TREE_AR, D.TREE_EN, D.SECTIONS, D.SUMMARY_AR, D.SUMMARY_EN, D.MCQ,
           '٢٦٪', '26%', 'cisa-d3.html', 'cisa-d5.html')


def d5():
    import cisa_d5 as D
    domain('cisa-d5.html', 'إتقان CIA › CISA › المجال الخامس', 'Itqan CIA › CISA › Domain 5',
           'المجال الخامس: حماية أصول المعلومات',
           'Domain 5: Protection of Information Assets',
           'أطر الأمن والضوابط المادية والبيئية وإدارة الهوية والوصول وأمن الشبكات والأطراف ومنع التسرب والتشفير والبنية التحتية للمفاتيح والسحابة والافتراضية والمحمول وIoT، ثم التوعية وأساليب الهجوم وأدوات الاختبار.',
           'Security frameworks, physical and environmental controls, identity and access, network and endpoint security, DLP, encryption and PKI, cloud and virtualisation, mobile and IoT, then awareness, attack methods and testing tools.',
           D.TREE_AR, D.TREE_EN, D.SECTIONS, D.SUMMARY_AR, D.SUMMARY_EN, D.MCQ,
           '٢٦٪', '26%', 'cisa-d4.html', 'cisa-mock.html')


if __name__ == '__main__':
    import sys
    what = sys.argv[1:] or ['hub']
    for w in what:
        {'hub': hub, 'd1': d1, 'd2': d2, 'd3': d3, 'd4': d4, 'd5': d5}[w]()
