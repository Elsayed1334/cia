#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني قسم CRMA داخل موقع إتقان CIA: صفحة القسم + صفحات الأقسام الثلاثة.
CRMA = Certification in Risk Management Assurance من معهد المراجعين الداخليين (The IIA)."""
import os
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'
IIA = 'https://www.theiia.org/en/certifications/crma/'
SYL = ('https://www.theiia.org/globalassets/site/certifications/'
       'certification-in-risk-management-assurance/crma-syllabus.pdf')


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
    {'type': 'p', 't': 'شهادة CRMA (Certification in Risk Management Assurance) هي شهادة معهد المراجعين الداخليين (The IIA) في تأكيد إدارة المخاطر. هي امتداد طبيعي لـCIA: CIA تعطيك أساس المراجعة الداخلية، وCRMA تخصّصك في تقييم منظومة المخاطر نفسها — هل إدارة المخاطر في المؤسسة تعمل فعلًا، وهل تقريرها للجنة المراجعة صادق وكافي.'},
    {'type': 'p', 't': 'الامتحان ١٢٠ سؤالًا في ١٥٠ دقيقة على ثلاثة أقسام: أدوار المراجعة الداخلية ومسؤولياتها ٢٠٪، حوكمة إدارة المخاطر ٢٥٪، تأكيد إدارة المخاطر ٥٥٪. النسب والأقسام من مخطط المنهج الرسمي الصادر عن IIA، والشرح هنا من تأليفنا.'},
]
HUB_INTRO_EN = [
    {'type': 'p', 't': 'CRMA (Certification in Risk Management Assurance) is The Institute of Internal Auditors’ certification in risk management assurance. It is the natural extension of CIA: CIA gives you the foundation of internal auditing, and CRMA specialises you in judging the risk management system itself — whether risk management in the organisation actually works, and whether what it reports to the audit committee is honest and complete.'},
    {'type': 'p', 't': 'The exam is 120 questions in 150 minutes across three sections: internal audit roles and responsibilities 20%, risk management governance 25%, risk management assurance 55%. The sections and weights come from the official syllabus published by The IIA; the explanations here are ours.'},
]

SECTIONS = [
    ('crma-s1.html', 'القسم الأول: أدوار المراجعة الداخلية ومسؤولياتها', 'Section 1: Internal Audit Roles and Responsibilities', '٢٠٪', '20%',
     'أدوار المراجعة الداخلية وكفاءاتها واستقلالها، وتنسيق جهود التأكيد والاعتماد على عمل الآخرين وخريطة التأكيد المؤسسية.'),
    ('crma-s2.html', 'القسم الثاني: حوكمة إدارة المخاطر', 'Section 2: Risk Management Governance', '٢٥٪', '25%',
     'أطر الحوكمة والمخاطر والرقابة وثقافة المخاطر، ودمج إدارة المخاطر في الاستراتيجية والأداء والتقارير والاستجابة للمخاطر الناشئة.'),
    ('crma-s3.html', 'القسم الثالث: تأكيد إدارة المخاطر', 'Section 3: Risk Management Assurance', '٥٥٪', '55%',
     'أساليب تقييم المخاطر والتحليلات، ثم عمليات التأكيد من تقييم التصميم إلى خطة المراجعة القائمة على المخاطر وتقييم الفاعلية، ثم التواصل مع الإدارة واللجنة.'),
]


def hub():
    body = []
    body.append('<div class="crumb"><span class="ar">إتقان CIA › CRMA</span><span class="en">Itqan CIA › CRMA</span></div>')
    body.append('<h1><span class="ar">CRMA — التأكيد في إدارة المخاطر</span><span class="en">CRMA — Certification in Risk Management Assurance</span></h1>')
    body.append('<p class="sub"><span class="ar">قسم كامل داخل موقع إتقان CIA: الأقسام الثلاثة بشرح عربي، أشجار فهم، حالات عملية بعين المراجع، مصطلحات، ملخصات، بنك أسئلة وامتحان محاكي ١٢٠ سؤالًا.</span>'
                '<span class="en">A full section inside Itqan CIA: the three sections explained, concept trees, practice cases through the auditor’s eye, key terms, summaries, a question bank and a 120-question mock exam.</span></p>')
    body.append('<div class="chips">' + ''.join(
        '<a class="chip" href="#s%d"><span class="ar">القسم %s</span><span class="en">Section %d</span></a>' % (i, ['الأول', 'الثاني', 'الثالث'][i - 1], i)
        for i in range(1, 4)) +
        '<a class="chip" href="crma-mock.html"><span class="ar">امتحان محاكي</span><span class="en">Mock exam</span></a>'
        '<a class="chip" href="' + SYL + '" target="_blank" rel="noopener"><span class="ar">المنهج الرسمي</span><span class="en">Official syllabus</span></a></div>')

    body.append(sec('ما هي CRMA ولمن تصلح', 'What CRMA is and who it suits', HUB_INTRO_AR, HUB_INTRO_EN))

    body.append(sec('الأقسام الثلاثة وأوزانها', 'The three sections and their weights', [
        {'type': 'p', 't': 'الأوزان من مخطط المنهج الرسمي لدى IIA، ومجموعها ١٠٠٪. اضغط على أي قسم تفتح صفحته كاملة.'},
        {'type': 'table', 'title': 'الأقسام', 'head': ['القسم', 'الوزن', 'ما يغطيه'],
         'rows': [[s[1], s[3], s[5]] for s in SECTIONS]},
        {'type': 'note', 't': 'الأرقام من المنهج الرسمي: %s — الشرح والترتيب هنا من تأليفنا.' % SYL},
    ], [
        {'type': 'p', 't': 'The weights come from The IIA’s official syllabus and add up to 100%. Selecting a section opens its full page.'},
        {'type': 'table', 'title': 'The sections', 'head': ['Section', 'Weight', 'What it covers'],
         'rows': [[s[2], s[4], s[5]] for s in SECTIONS]},
        {'type': 'note', 't': 'Figures from the official syllabus: %s — the explanations and ordering here are ours.' % SYL},
    ]))

    cards = ''.join('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
                    '<span><span class="ar">الوزن %s</span><span class="en">Weight %s</span></span></a>' % (s[0], s[1], s[2], s[3], s[4])
                    for s in SECTIONS)
    body.append('<section class="sec" id="s1"><h2><span class="ar">ادخل على الأقسام</span><span class="en">Open a section</span></h2><div class="grid">%s</div></section>' % cards)

    body.append(sec('متطلبات الشهادة', 'Certification requirements', [
        {'type': 'ul', 'items': [
            'لا تشترط CRMA الآن الحصول على CIA قبلها؛ الشرط أُزيل وأصبحت شهادة مستقلة.',
            'شرط الخبرة يعتمد على مؤهلك الدراسي: ماجستير أو أعلى سنة خبرة في المراجعة الداخلية، بكالوريوس سنتان، وبدون درجة جامعية خمس سنوات (منها سنتان في آخر ثلاث).',
            'الخبرة المقبولة تُقرأ من قائمة IIA الرسمية: مراجعة داخلية، ضمان جودة، إدارة مخاطر، امتثال، مراجعة خارجية، ورقابة داخلية.',
            'لك أن تدخل الامتحان قبل استكمال الخبرة، وتكملها خلال سنتين من قبولك في البرنامج.',
            'بعد القبول يكون أمامك سنتان لإتمام الامتحان.']},
        {'type': 'note', 't': 'الشروط أعلاه من صفحة الشهادة الرسمية لدى IIA: %s — وتُقرأ منها دائمًا لأنها تُحدَّث.' % IIA},
    ], [
        {'type': 'ul', 'items': [
            'CRMA no longer requires the CIA credential first; that prerequisite was removed and it now stands alone.',
            'The experience requirement depends on your education: a master’s degree or higher needs one year of internal audit experience, a bachelor’s degree two years, and no degree five years (two of them within the last three).',
            'Accepted experience is read from The IIA’s own list: internal audit, quality assurance, risk management, compliance, external audit, and internal control.',
            'You may sit the exam before completing the experience, and must complete it within two years of acceptance into the programme.',
            'Once approved, you have two years to complete the exam.']},
        {'type': 'note', 't': 'The conditions above come from The IIA’s official certification page: %s — always read them there, as they are updated.' % IIA},
    ]))

    body.append(sec('الامتحان والرسوم', 'The exam and the fees', [
        {'type': 'table', 'title': 'شكل الامتحان', 'head': ['البند', 'القيمة'],
         'rows': [['عدد الأسئلة', '١٢٠ سؤالًا'],
                  ['مدة الامتحان', '١٥٠ دقيقة'],
                  ['الأقسام', 'ثلاثة (٢٠٪ / ٢٥٪ / ٥٥٪)'],
                  ['شرط CIA المسبق', 'غير مطلوب'],
                  ['مدة إتمام الامتحان بعد القبول', 'سنتان']]},
        {'type': 'table', 'title': 'الرسوم الرسمية', 'head': ['البند', 'عضو IIA', 'غير عضو'],
         'rows': [['طلب التقديم', '١٠٠ دولار', '٢٢٠ دولارًا'],
                  ['رسم الامتحان', '٤٦٥ دولارًا', '٦١٠ دولارات']]},
        {'type': 'ul', 'items': [
            'التقديم والتسجيل عبر نظام إدارة المرشحين CCMS لدى IIA بعد اعتماد المستندات.',
            'الرسوم غير قابلة للاسترداد أو التحويل.',
            'خارج أمريكا الشمالية يُراجع المعهد الوطني في بلدك للعضوية والرسوم والضرائب.']},
        {'type': 'note', 't': 'الأسئلة والمدة والرسوم كلها من صفحة الشهادة الرسمية: %s — لا تأخذ رقمًا من مصدر آخر.' % IIA},
    ], [
        {'type': 'table', 'title': 'Exam shape', 'head': ['Item', 'Value'],
         'rows': [['Questions', '120'],
                  ['Exam time', '150 minutes'],
                  ['Sections', 'Three (20% / 25% / 55%)'],
                  ['CIA prerequisite', 'Not required'],
                  ['Time to complete the exam after approval', 'Two years']]},
        {'type': 'table', 'title': 'Official fees', 'head': ['Item', 'IIA member', 'Non-member'],
         'rows': [['Application', 'US$100', 'US$220'],
                  ['Exam', 'US$465', 'US$610']]},
        {'type': 'ul', 'items': [
            'Apply and register through The IIA’s Certification Candidate Management System (CCMS) once your documents are approved.',
            'Fees are non-refundable and non-transferable.',
            'Outside North America, contact your National Institute for membership, pricing and applicable taxes.']},
        {'type': 'note', 't': 'Questions, duration and fees all come from the official certification page: %s — never take a figure from another source.' % IIA},
    ]))

    body.append(sec('علاقة CRMA بـCIA والمسار بينهما', 'How CRMA relates to CIA, and the path between them', [
        {'type': 'p', 't': 'CIA تعطي الصورة الكاملة لوظيفة المراجعة الداخلية بثلاثة أجزاء: الأساسيات، وتنفيذ المهمة، وإدارة الوظيفة. وCRMA تأخذ جزءًا واحدًا منها — المخاطر — وتعمّقه إلى حد التأكيد: هل ما تدّعيه الإدارة عن إدارة المخاطر يمكن الاعتماد عليه. لذلك من يحمل CIA يبدأ CRMA وهو يعرف نصف المادة، ومن يحمل CRMA ثم يريد CIA يبدأ من الجزء الأول والثاني.'},
        {'type': 'table', 'title': 'أين يتقابلان وأين يفترقان', 'head': ['الموضوع', 'CIA', 'CRMA'],
         'rows': [['أساسيات المراجعة ومعاييرها', 'الجزء الأول', 'يُفترض أنها معروفة، وتُستخدم في القسم الأول'],
                  ['إدارة المخاطر', 'الجزء الأول (نسبة محدودة)', 'الأقسام الثلاثة كلها'],
                  ['تخطيط المهمة القائم على المخاطر', 'الجزء الثاني', 'القسم الثالث'],
                  ['الحوكمة والثقافة', 'الجزء الأول', 'القسم الثاني'],
                  ['التواصل مع اللجنة والإدارة', 'الجزء الثاني والثالث', 'القسم الثالث']]},
        {'type': 'p', 't': 'المسار العملي: ابدأ بـCIA إن لم تكن تعمل في المراجعة الداخلية أصلًا، لأنها تعطيك اللغة والأساس. وإن كنت مراجعًا داخليًا بالفعل وتعمل على المخاطر أو تريد الانتقال إليها، فـCRMA أقرب طريق لتخصص واضح. والاثنتان معًا هما الشكل المعتاد لرئيس وظيفة المراجعة الداخلية.'},
        {'type': 'note', 't': 'أجزاء CIA لها صفحاتها داخل الموقع، وقسم CISA له صفحته أيضًا؛ هذا القسم يغطي CRMA فقط ولا يغيّر محتوى غيره.'},
    ], [
        {'type': 'p', 't': 'CIA gives the whole picture of the internal audit function across three parts: fundamentals, engagement execution, and running the function. CRMA takes one of those areas — risk — and deepens it to the level of assurance: whether management’s claims about risk management can be relied on. So a CIA holder starts CRMA already knowing half the material, and a CRMA holder who wants CIA starts from Parts 1 and 2.'},
        {'type': 'table', 'title': 'Where they meet and where they part', 'head': ['Subject', 'CIA', 'CRMA'],
         'rows': [['Audit fundamentals and standards', 'Part 1', 'Assumed known, and used in Section 1'],
                  ['Risk management', 'Part 1 (limited share)', 'All three sections'],
                  ['Risk-based engagement planning', 'Part 2', 'Section 3'],
                  ['Governance and culture', 'Part 1', 'Section 2'],
                  ['Communication with the board and management', 'Parts 2 and 3', 'Section 3']]},
        {'type': 'p', 't': 'The practical path: start with CIA if you do not already work in internal audit, because it gives you the language and the foundation. If you are already an internal auditor working on risk, or moving into it, CRMA is the shorter route to a clear specialism. Holding both is the usual shape of a head of internal audit.'},
        {'type': 'note', 't': 'CIA Parts have their own pages on this site, and the CISA section has its own; this section covers CRMA only and changes nothing else.'},
    ]))

    write('crma.html', 'CRMA — التأكيد في إدارة المخاطر | إتقان CIA',
          'قسم CRMA داخل إتقان CIA: الأقسام الثلاثة بشرح عربي كامل، أشجار فهم، حالات عملية، مصطلحات، بنك أسئلة وامتحان محاكي ١٢٠ سؤالًا، ومتطلبات الشهادة والرسوم من IIA.',
          ''.join(body))


def qblock(q, lang):
    opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], B.esc(o)) for k, o in enumerate(q['opts']))
    if lang == 'ar':
        return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div></div></details>'
                % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))
    return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
            '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
            '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div></div></details>'
            % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))


def section_page(slug, crumb_ar, crumb_en, t_ar, t_en, sub_ar, sub_en, tree_ar, tree_en,
                 sections, summary_ar, summary_en, mcqs, weight_ar, weight_en, prev=None, nxt=None):
    body = []
    body.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (crumb_ar, crumb_en))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (t_ar, t_en))
    body.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (sub_ar, sub_en))
    chips = ''.join('<a class="chip" href="#s%d"><span class="ar">%s</span><span class="en">%s</span></a>' % (i, s[0], s[1])
                    for i, s in enumerate(sections, 1))
    chips += ('<a class="chip" href="#q"><span class="ar">أسئلة</span><span class="en">Questions</span></a>'
              '<a class="chip" href="crma.html"><span class="ar">قسم CRMA</span><span class="en">CRMA section</span></a>'
              '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a>' % slug.replace('.html', ''))
    body.append('<div class="chips">%s</div>' % chips)
    body.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    B.block({'type': 'tree', 'items': tree_ar}, 'ar'),
                    B.block({'type': 'tree', 'items': tree_en}, 'en')))
    for i, s in enumerate(sections, 1):
        body.append(sec(s[0], s[1], s[2], s[3], sid='s%d' % i))
    body.append(sec('ملخص القسم', 'Section summary',
                    [{'type': 'ul', 'items': summary_ar}], [{'type': 'ul', 'items': summary_en}]))
    qa = []
    for j, q in enumerate(mcqs, 1):
        q['ar']['_n'] = j
        q['en']['_n'] = j
        qa.append((qblock(q['ar'], 'ar'), qblock(q['en'], 'en')))
    body.append('<section class="sec" id="q"><h2><span class="ar">أسئلة القسم (%s)</span><span class="en">Section questions (%s)</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    weight_ar, weight_en, ''.join(a for a, _ in qa), ''.join(b for _, b in qa)))
    nav = []
    if prev:
        nav.append('<a class="chip" href="%s"><span class="ar">القسم السابق</span><span class="en">Previous section</span></a>' % prev)
    if nxt:
        nav.append('<a class="chip" href="%s"><span class="ar">القسم التالي</span><span class="en">Next section</span></a>' % nxt)
    nav.append('<a class="chip" href="crma.html"><span class="ar">كل الأقسام</span><span class="en">All sections</span></a>')
    body.append('<div class="chips" style="margin-top:18px">%s</div>' % ''.join(nav))
    write(slug, '%s | إتقان CIA' % t_ar, sub_ar, ''.join(body))


def s1():
    import crma_s1 as D
    section_page('crma-s1.html', 'إتقان CIA › CRMA › القسم الأول', 'Itqan CIA › CRMA › Section 1',
                 'القسم الأول: أدوار المراجعة الداخلية ومسؤولياتها',
                 'Section 1: Internal Audit Roles and Responsibilities',
                 D.SUB_AR, D.SUB_EN, D.TREE_AR, D.TREE_EN, D.SECTIONS,
                 D.SUMMARY_AR, D.SUMMARY_EN, D.MCQS, '٢٠٪', '20%', nxt='crma-s2.html')


def s2():
    import crma_s2 as D
    section_page('crma-s2.html', 'إتقان CIA › CRMA › القسم الثاني', 'Itqan CIA › CRMA › Section 2',
                 'القسم الثاني: حوكمة إدارة المخاطر',
                 'Section 2: Risk Management Governance',
                 D.SUB_AR, D.SUB_EN, D.TREE_AR, D.TREE_EN, D.SECTIONS,
                 D.SUMMARY_AR, D.SUMMARY_EN, D.MCQS, '٢٥٪', '25%', prev='crma-s1.html', nxt='crma-s3.html')


def s3():
    import crma_s3 as D
    section_page('crma-s3.html', 'إتقان CIA › CRMA › القسم الثالث', 'Itqan CIA › CRMA › Section 3',
                 'القسم الثالث: تأكيد إدارة المخاطر',
                 'Section 3: Risk Management Assurance',
                 D.SUB_AR, D.SUB_EN, D.TREE_AR, D.TREE_EN, D.SECTIONS,
                 D.SUMMARY_AR, D.SUMMARY_EN, D.MCQS, '٥٥٪', '55%', prev='crma-s2.html')


if __name__ == '__main__':
    import sys
    what = sys.argv[1] if len(sys.argv) > 1 else 'hub'
    if what == 'hub':
        hub()
    elif what in ('s1', 's2', 's3'):
        globals()[what]()
    else:
        hub(); s1(); s2(); s3()
