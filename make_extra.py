# -*- coding: utf-8 -*-
"""صفحات إضافية: التسجيل والرسوم والمواعيد، وصفحة الصيغ والمعادلات الشاملة."""
import os, sys, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

def tw(head, rows):
    th = ''.join('<th>%s</th>' % h for h in head)
    tr = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)

def sec(title_ar, title_en, ar_html, en_html):
    return ('<section class="sec"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
            '<div class="ar">%s</div><div class="en">%s</div></section>' % (esc(title_ar), esc(title_en), ar_html, en_html))

def pdf_from(htmlname, pdfname):
    src = os.path.join(ROOT, htmlname)
    dst = os.path.join(ROOT, 'pdfs', pdfname)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + dst, 'file://' + src],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    print('pdf', dst, os.path.getsize(dst) if os.path.exists(dst) else 0)

def gen_register():
    body = []
    body.append('<h1><span class="ar">التسجيل والرسوم والمواعيد</span><span class="en">Registration, fees and dates</span></h1>')
    body.append('<p class="sub"><span class="ar">كل ما تحتاجه قبل الدفع: خطوات التسجيل، شروط الأهلية، الرسوم الرسمية بالأرقام، مدة الصلاحية، إعادة الجدولة، وسياسة الإعادة والدرجات. الأرقام منشورة كما هي على موقع IIA في ٢٥ ديسمبر ٢٠٢٦، ورسوم IIA تتغير في ٤ يناير ٢٠٢٧.</span>'
                '<span class="en">What you need before paying: the application steps, eligibility, the official fees, validity windows, rescheduling, retake and scoring. Figures are as published by The IIA on 25 December 2026, and IIA pricing changes on 4 January 2027.</span></p>')
    body.append('<div class="note"><span class="ar">قبل أي شيء: الاختبار بالعربية ما زال على <b>مخطط ٢٠١٩</b> حتى ٢٧ ديسمبر ٢٠٢٦، وينتقل إلى <b>مخطط ٢٠٢٥</b> في ٢٨ ديسمبر ٢٠٢٦. هذا الموقع مبني على مخطط ٢٠٢٥، وهو ما سيُختبر بالعربية من ٢٨ ديسمبر ٢٠٢٦. التفصيل في القسم السادس.</span>'
                '<span class="en">First things first: the Arabic exam is still on the <b>2019 syllabus</b> through 27 December 2026 and moves to the <b>2025 syllabus</b> on 28 December 2026. This site is built on the 2025 syllabus, which is what the Arabic exam will test from 28 December 2026. Details in section 6.</span></div>')

    # 1 steps
    ar = '<ol>' + ''.join('<li>%s</li>' % x for x in [
        'أنشئ حساب IIA Global ثم ملفًا في نظام CCMS (مجانًا).',
        'اختر برنامج CIA وقدّم الطلب وادفع رسم الطلب.',
        'ارفع المستندات: إثبات التعليم (شهادة أو كشف درجات)، وهوية حكومية بالصورة، والمرجع الشخصي (Character Reference).',
        'انتظر الموافقة على الطلب. بعد دفع الرسم لديك ٩٠ يومًا لإكمال الطلب.',
        'بعد الموافقة: سجّل لكل جزء تقدم له وادفع رسمه على حدة.',
        'بعد دفع رسم الجزء لديك ١٨٠ يومًا لحجز الموعد والحضور (مركز Pearson VUE أو الاختبار المراقب عن بُعد).',
        'بعد النجاح في الأجزاء الثلاثة: وثّق خبرة العمل عبر CCMS، ولا تُمنح الشهادة قبل التحقق منها.']) + '</ol>'
    en = '<ol>' + ''.join('<li>%s</li>' % x for x in [
        'Create an IIA Global Account and a profile in CCMS (free).',
        'Select the CIA program, submit the application and pay the application fee.',
        'Upload the documents: proof of education, a government-issued photo ID and a character reference.',
        'Wait for approval. Once payment is processed you have 90 days to complete the application.',
        'After approval, register for each part you are sitting and pay that part’s fee.',
        'Once a part fee is paid you have 180 days to schedule and sit it, at a Pearson VUE test centre or online proctored.',
        'After passing all three parts, verify your experience in CCMS; the certification is not granted before that verification.']) + '</ol>'
    body.append(sec('١) خطوات التسجيل', '1) The application steps', ar, en))

    # 2 eligibility
    rows = [
        ('ماجستير أو ما يعادله أو أعلى', 'Master’s degree or equivalent or higher', 'سنة خبرة', '1 year'),
        ('بكالوريوس أو ما يعادله', 'Bachelor’s degree or equivalent', 'سنتان خبرة', '2 years'),
        ('حامل IAP نشط', 'Active Internal Audit Practitioner', 'إعفاء من الجزء الأول + ٥ سنوات خبرة (منها سنتان في آخر ٣ سنوات)', 'Part 1 waiver + 5 years (2 of them in the last 3)'),
        ('طالب جامعي نشط أو بلا درجة', 'Active student or without a degree', 'مسار IAP أولًا ثم التقدم لـCIA بإعفاء الجزء الأول', 'IAP route first, then CIA with a Part 1 waiver'),
    ]
    ar = tw(['المؤهل', 'الخبرة المطلوبة'], [[a, c] for a, b, c, d in rows])
    en = tw(['Education', 'Experience required'], [[b, d] for a, b, c, d in rows])
    ar += ('<p>الخبرة المقبولة لا تقتصر على «مراجع داخلي» بالعنوان: تُحتسب الخبرة في المراجعة الداخلية، وضمان الجودة، وإدارة المخاطر، والتدقيق والتقييم، والامتثال، والمراجعة الخارجية، والرقابة الداخلية.</p>'
           '<p>يمكنك التقدم للاختبار قبل استكمال سنوات الخبرة، لكن الشهادة لا تُمنح قبل التحقق منها. ومدة البرنامج <b>ثلاث سنوات</b> من تاريخ قبولك لإكمال الأجزاء الثلاثة وتقديم إثبات الخبرة.</p>')
    en += ('<p>Accepted experience is not limited to a job titled “internal auditor”: internal audit, quality assurance, risk management, audit and assessment, compliance, external audit and internal control all count.</p>'
           '<p>You may sit the exam before completing the experience years, but the certification is not granted before it is verified. The program window is <b>three years</b> from acceptance to complete all three parts and submit proof of experience.</p>')
    body.append(sec('٢) شروط الأهلية', '2) Eligibility', ar, en))

    # 3 fees
    fee_rows = [
        ('رسم الطلب', 'Application fee', '١٢٠', '120', '٢٤٠', '240'),
        ('الجزء الأول', 'Part 1 exam', '٣١٠', '310', '٤٤٥', '445'),
        ('الجزء الثاني', 'Part 2 exam', '٢٨٠', '280', '٤١٥', '415'),
        ('الجزء الثالث', 'Part 3 exam', '٢٨٠', '280', '٤١٥', '415'),
        ('تمديد تسجيل الاختبار ٧٥ يومًا', 'Exam registration extension (75 days)', '١٠٠', '100', '١٠٠', '100'),
        ('إعادة جدولة أو إلغاء الموعد', 'Reschedule or cancel an appointment', '٧٥', '75', '٧٥', '75'),
        ('تمديد مدة البرنامج ١٢ شهرًا (مرة واحدة)', 'Program eligibility extension, 12 months (once)', '٢٧٥', '275', '٢٧٥', '275'),
        ('تجديد الشهادة السنوي', 'Annual certification renewal', '٣٠', '30', '١٢٠', '120'),
    ]
    ar = tw(['البند', 'عضو IIA (دولار)', 'غير عضو (دولار)'], [[a, c, e] for a, b, c, d, e, f in fee_rows])
    en = tw(['Item', 'IIA member (USD)', 'Non-member (USD)'], [[b, d, f] for a, b, c, d, e, f in fee_rows])
    ar += ('<div class="calc"><div style="font-weight:800;margin:0 0 6px">إجمالي التكلفة لمن يجتاز من أول محاولة</div>'
           '<div class="cl"><span>عضو: ١٢٠ + ٣١٠ + ٢٨٠ + ٢٨٠</span><b>٩٩٠ دولارًا</b></div>'
           '<div class="cl"><span>غير عضو: ٢٤٠ + ٤٤٥ + ٤١٥ + ٤١٥</span><b>١٬٥١٥ دولارًا</b></div>'
           '<div class="cl"><span>الفرق</span><b>٥٢٥ دولارًا</b></div>'
           '<div class="cl"><span>كل محاولة إعادة = رسم الجزء مرة أخرى</span><b>+ ٢٨٠ إلى ٤٤٥</b></div></div>'
           '<p>كل الرسوم غير قابلة للاسترداد وغير قابلة للتحويل. وخصم العضو يُطبَّق فقط إذا كانت العضوية سارية ومظهرة في حساب CCMS قبل تقديم الطلب. خارج أمريكا الشمالية، يُطلب منك مراجعة المعهد الوطني المحلي لمعرفة العضوية والرسوم والضرائب المطبقة.</p>'
           '<p class="fine">تنبيه: IIA أعلنت أن الأسعار ستتغير بدءًا من ٤ يناير ٢٠٢٧. الأرقام أعلاه هي السارية حتى ذلك التاريخ.</p>')
    en += ('<div class="calc"><div style="font-weight:800;margin:0 0 6px">Total cost for a candidate who passes first time</div>'
           '<div class="cl"><span>Member: 120 + 310 + 280 + 280</span><b>USD 990</b></div>'
           '<div class="cl"><span>Non-member: 240 + 445 + 415 + 415</span><b>USD 1,515</b></div>'
           '<div class="cl"><span>Difference</span><b>USD 525</b></div>'
           '<div class="cl"><span>Each retake costs the part fee again</span><b>+ 280 to 445</b></div></div>'
           '<p>All fees are non-refundable and non-transferable. The member rate applies only if membership is active and visible in CCMS before the application is submitted. Outside North America, contact your National Institute for membership, pricing and applicable taxes.</p>'
           '<p class="fine">Note: The IIA has announced that pricing changes from 4 January 2027. The figures above are those in force until then.</p>')
    body.append(sec('٣) الرسوم الرسمية', '3) The official fees', ar, en))

    # 4 dates and validity
    ar = ('<ul>'
          '<li><b>مدة صلاحية تسجيل الجزء:</b> ١٨٠ يومًا من دفع الرسم، للجدولة والحضور. يمكن إعادة الجدولة داخل المدة برسم ٧٥ دولارًا لـPearson VUE.</li>'
          '<li><b>تمديد التسجيل:</b> ٧٥ يومًا إضافية بـ١٠٠ دولار.</li>'
          '<li><b>مدة البرنامج:</b> ٣ سنوات من قبولك لإكمال الأجزاء الثلاثة وإثبات الخبرة، وتمديدها ١٢ شهرًا بـ٢٧٥ دولارًا مرة واحدة فقط.</li>'
          '<li><b>لا نوافذ اختبار محددة:</b> الحجز متاح على مدار السنة في مراكز Pearson VUE وفي الاختبار المراقب عن بُعد (OnVUE)، مع مراعاة التوفر.</li>'
          '<li><b>عدم الحضور:</b> يُسجَّل «No-Show» وتفقد رسم الجزء كاملًا، وتحتاج تسجيلًا جديدًا بالدفع.</li>'
          '<li><b>إعادة الاختبار:</b> لا حد لعدد المحاولات داخل مدة البرنامج، وأقرب موعد لإعادة جزء رسبت فيه هو ٦٠ يومًا من تاريخ آخر محاولة، برسم جديد.</li>'
          '<li><b>إلغاء من جانب Pearson VUE:</b> إذا أُغلق المركز وأُلغي الموعد من جهتهم، يُعفى رسم الإلغاء تلقائيًا.</li></ul>')
    en = ('<ul>'
          '<li><b>Part registration validity:</b> 180 days from payment to schedule and sit. Rescheduling inside that period costs USD 75, paid to Pearson VUE.</li>'
          '<li><b>Registration extension:</b> 75 additional days for USD 100.</li>'
          '<li><b>Program window:</b> three years from acceptance to finish all three parts and verify experience; a 12-month extension costs USD 275 and is available once.</li>'
          '<li><b>No fixed testing windows:</b> appointments are available year round at Pearson VUE centres and through online proctoring (OnVUE), subject to availability.</li>'
          '<li><b>No-show:</b> recorded as a no-show, the part fee is forfeited, and a new paid registration is required.</li>'
          '<li><b>Retakes:</b> no limit on attempts within the program window; the earliest retake of a failed part is 60 days after the last attempt, with a new fee.</li>'
          '<li><b>Centre cancellation:</b> if Pearson VUE closes the centre and cancels the appointment, the cancellation fee is waived automatically.</li></ul>')
    body.append(sec('٤) المواعيد ومدة الصلاحية', '4) Dates and validity windows', ar, en))

    # 5 scoring
    ar = ('<p>الدرجة الخام تُحوَّل إلى مقياس من <b>٢٥٠ إلى ٧٥٠</b>، والنجاح <b>٦٠٠</b> أو أعلى. من ينجح لا يظهر له رقم في تقرير الدرجة، ومن يرسب يحصل على درجته الرقمية وقائمة بمجالات المنهج التي تحتاج تحسينًا.</p>'
          '<p>النتيجة غير الرسمية تُطبع في المركز بعد الاختبار، ويُحدَّث سجلك في CCMS عادة خلال ٤٨ ساعة.</p>')
    en = ('<p>The raw score is converted to a scale from <b>250 to 750</b>, and <b>600</b> or above is a pass. A passing report shows only the pass; a failing report shows the numeric score and the syllabus domains needing improvement.</p>'
          '<p>An unofficial score report is printed at the centre, and your CCMS record updates typically within 48 hours.</p>')
    body.append(sec('٥) الدرجات', '5) Scoring', ar, en))

    # 6 languages
    ar = ('<p>الاختبار متاح بأربع عشرة لغة، منها <b>العربية</b>. وحالة العربية الآن مهمة لمن يذاكر بالعربية:</p>'
          '<ul><li>العربية متاحة على <b>مخطط ٢٠١٩</b> حتى <b>٢٧ ديسمبر ٢٠٢٦</b>.</li>'
          '<li>تنتقل العربية إلى <b>مخطط ٢٠٢٥</b> في <b>٢٨ ديسمبر ٢٠٢٦</b>.</li></ul>'
          '<p>ومخطط ٢٠١٩ ثلاثة أجزاء بأسماء مختلفة: الجزء الأول أساسيات المراجعة الداخلية (Internal Audit Basics) ١٢٥ سؤالًا في ١٥٠ دقيقة، والثاني ممارسة المراجعة الداخلية (Internal Audit Practice) ١٠٠ سؤال في ١٢٠ دقيقة، والثالث عناصر معرفة المراجعة الداخلية (Internal Audit Knowledge Elements) ١٠٠ سؤال في ١٢٠ دقيقة. الأسماء والمحتوى تختلف عن مخطط ٢٠٢٥، لكن الموضوعات الجوهرية واحدة.</p>'
          '<p>هذا الموقع مبني على <b>مخطط ٢٠٢٥</b>: الجزء الأول أساسيات المراجعة الداخلية، والثاني تنفيذ مهمة المراجعة، والثالث وظيفة المراجعة الداخلية. وهو ما سيُختبر بالعربية من ٢٨ ديسمبر ٢٠٢٦.</p>')
    en = ('<p>The exam is offered in fourteen languages, including <b>Arabic</b>. The Arabic situation matters for anyone studying in Arabic:</p>'
          '<ul><li>Arabic is on the <b>2019 syllabus</b> through <b>27 December 2026</b>.</li>'
          '<li>Arabic moves to the <b>2025 syllabus</b> on <b>28 December 2026</b>.</li></ul>'
          '<p>The 2019 syllabus has three parts under different names: Part 1 Internal Audit Basics (125 questions in 150 minutes), Part 2 Internal Audit Practice (100 questions in 120 minutes) and Part 3 Internal Audit Knowledge Elements (100 questions in 120 minutes). The names and the split differ from the 2025 syllabus, but the core subject matter is the same.</p>'
          '<p>This site is built on the <b>2025 syllabus</b>: Part 1 Internal Audit Fundamentals, Part 2 Internal Audit Engagement and Part 3 Internal Audit Function, which is what the Arabic exam tests from 28 December 2026.</p>')
    body.append(sec('٦) اللغات ومخطط ٢٠١٩ للعربية', '6) Languages and the Arabic 2019 syllabus', ar, en))

    # 7 tips
    ar = ('<ul><li>العضوية توفّر ٥٢٥ دولارًا على المسار الكامل، فاحسبها قبل الطلب.</li>'
          '<li>لا تدفع رسم جزء قبل أن تكون مستعدًا للجلوس خلال ١٨٠ يومًا.</li>'
          '<li>إعادة الجدولة أرخص من عدم الحضور: ٧٥ دولارًا مقابل رسم الجزء كاملًا.</li>'
          '<li>التمديدات أغلى من التخطيط: ١٠٠ دولار لـ٧٥ يومًا، و٢٧٥ دولارًا لسنة كاملة.</li>'
          '<li>سجّل الجزء الذي تذاكره الآن فقط، لأن العداد يبدأ من الدفع لا من المذاكرة.</li></ul>')
    en = ('<ul><li>Membership saves USD 525 across the full path, so price it before applying.</li>'
          '<li>Do not pay a part fee before you can realistically sit within 180 days.</li>'
          '<li>Rescheduling is cheaper than not showing up: USD 75 against the whole part fee.</li>'
          '<li>Extensions cost more than planning: USD 100 for 75 days and USD 275 for a full year.</li>'
          '<li>Register only for the part you are studying now, because the clock starts at payment.</li></ul>')
    body.append(sec('٧) قرارات توفّر عليك مالًا', '7) Decisions that save you money', ar, en))

    # 8 sources
    src = ('<ul><li><a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">IIA — Internal audit certification pricing</a></li>'
           '<li><a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">IIA — Certified Internal Auditor (eligibility, languages, fees)</a></li>'
           '<li><a href="https://www.theiia.org/globalassets/documents/certifications/certification-handbook/certification-candidate-handbook-enu.pdf" target="_blank" rel="noopener">IIA — Certification Candidate Handbook (PDF)</a></li>'
           '<li><a href="https://www.theiia.org/en/certifications/access-ccms/" target="_blank" rel="noopener">IIA — CCMS and cancellation/reschedule fees</a></li>'
           '<li><a href="https://service.iiacustomersupport.org/support/solutions/articles/153000261798-1-what-is-the-difference-between-cia-certification-program-eligibility-window-and-the-cia-exam-regis" target="_blank" rel="noopener">IIA Support — eligibility window vs exam registration window</a></li></ul>'
           '<p class="fine">راجع هذه الصفحات قبل الدفع: الرسوم والمواعيد تتغير، والأرقام هنا بتاريخ ٢٥ ديسمبر ٢٠٢٦.</p>')
    src_en = ('<ul><li><a href="https://www.theiia.org/en/certifications/new-to-certification/Pricing/" target="_blank" rel="noopener">IIA — Internal audit certification pricing</a></li>'
              '<li><a href="https://www.theiia.org/en/certifications/cia/" target="_blank" rel="noopener">IIA — Certified Internal Auditor (eligibility, languages, fees)</a></li>'
              '<li><a href="https://www.theiia.org/globalassets/documents/certifications/certification-handbook/certification-candidate-handbook-enu.pdf" target="_blank" rel="noopener">IIA — Certification Candidate Handbook (PDF)</a></li>'
              '<li><a href="https://www.theiia.org/en/certifications/access-ccms/" target="_blank" rel="noopener">IIA — CCMS and cancellation/reschedule fees</a></li>'
              '<li><a href="https://service.iiacustomersupport.org/support/solutions/articles/153000261798-1-what-is-the-difference-between-cia-certification-program-eligibility-window-and-the-cia-exam-regis" target="_blank" rel="noopener">IIA Support — eligibility window vs exam registration window</a></li></ul>'
              '<p class="fine">Check these pages before paying: fees and dates change, and the figures here are as of 25 December 2026.</p>')
    body.append(sec('٨) المصادر الرسمية', '8) Official sources', src, src_en))

    open(os.path.join(ROOT, 'register.html'), 'w', encoding='utf-8').write(
        B.page('تسجيل CIA والرسوم والمواعيد — إتقان CIA',
               'رسوم CIA الرسمية وشروط الأهلية ومدد الصلاحية وإعادة الجدولة وسياسة الإعادة، مع تنبيه مخطط ٢٠١٩ للعربية.',
               SITE + '/register.html', ''.join(body)))
    print('register.html')
    pdf_from('register.html', 'register.pdf')

def gen_formulas():
    body = []
    body.append('<h1><span class="ar">الصيغ والمعادلات الشاملة</span><span class="en">The complete formula sheet</span></h1>')
    body.append('<p class="sub"><span class="ar">كل معادلة وقاعدة قرار في الأجزاء الثلاثة، مجموعة في صفحة واحدة قابلة للطباعة: مخاطر التدقيق، الأهمية النسبية، العينات، الإسقاط، تخطيط الموارد، المتابعة، القيمة، والتقييم المالي. مع ملف PDF للتحميل.</span>'
                '<span class="en">Every formula and decision rule across the three parts in one printable page: audit risk, materiality, sampling, projection, resourcing, follow-up, value and financial evaluation. With a PDF download.</span></p>')
    body.append('<div class="chips"><a class="chip" href="pdfs/formulas.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a></div>')

    def tbl(title_ar, title_en, head, rows):
        return sec(title_ar, title_en, tw(head, rows), tw(head, rows))

    # A: risk model
    rows = [
        ('مخاطر التدقيق', 'Audit risk', 'AR = IR × CR × DR', 'AR = IR × CR × DR'),
        ('مخاطر الاكتشاف المطلوبة', 'Required detection risk', 'DR = AR ÷ (IR × CR)', 'DR = IR × CR'),
        ('مخاطر الكشف النهائية', 'Achieved detection risk', 'DR = AR ÷ (IR × CR) بعد التقييم', 'after assessing IR and CR'),
        ('مخاطر العينة', 'Sampling risk', 'نقص في الأدلة أو سوء تطبيق الإجراء', 'insufficient evidence or misapplied procedure'),
        ('المخاطر غير المتعلقة بالعينة', 'Non-sampling risk', 'خطأ في الحكم أو التفسير', 'judgment or interpretation error'),
    ]
    ar = tw(['المفهوم', 'الصيغة أو القاعدة'], [[a, c] for a, b, c, d in rows])
    en = tw(['Concept', 'Formula or rule'], [[b, d] for a, b, c, d in rows])
    body.append(sec('١) نموذج مخاطر التدقيق', '1) The audit risk model', ar, en))

    # B: materiality
    rows = [
        ('الأهمية النسبية الإجمالية', 'Overall materiality', '٥٪ من الربح قبل الضريبة، أو ١٪ من الإيراد، أو ٢٪ من إجمالي الأصول، أو ٥٪ من حقوق الملكية', '5% of profit before tax, 1% of revenue, 2% of total assets or 5% of equity'),
        ('أهمية الأداء', 'Performance materiality', '٥٠–٧٥٪ من الأهمية الإجمالية', '50–75% of overall materiality'),
        ('الحد التافه بوضوح', 'Clearly trivial threshold', '٥٪ من الأهمية الإجمالية', '5% of overall materiality'),
        ('المبلغ المقبول للتحريف', 'Tolerable misstatement', 'عادة أهمية الأداء موزعة على الحسابات', 'usually performance materiality allocated across accounts'),
        ('تصحيح التحريفات', 'Correction rule', 'تصحيح كل التحريفات المعروفة، وتقييم غير المصححة مجتمعة', 'correct all known misstatements and evaluate uncorrected ones in aggregate'),
    ]
    ar = tw(['المفهوم', 'القاعدة الشائعة'], [[a, c] for a, b, c, d in rows])
    en = tw(['Concept', 'Common rule'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٢) الأهمية النسبية', '2) Materiality', ar, en))

    # C: sampling
    rows = [
        ('فترة العينة (MUS)', 'Sampling interval (MUS)', 'فترة العينة = المبلغ المقبول للتحريف ÷ معامل الموثوقية', 'Interval = tolerable misstatement ÷ reliability factor'),
        ('حجم العينة (MUS)', 'Sample size (MUS)', 'حجم العينة = القيمة الدفترية للمجتمع ÷ فترة العينة', 'n = population book value ÷ interval'),
        ('التحريف المُسقَط (بالتناسب)', 'Projected misstatement (ratio)', 'التحريف في العينة ÷ القيمة الدفترية للعينة × القيمة الدفترية للمجتمع', 'misstatement in sample ÷ sample book value × population book value'),
        ('التحريف المُسقَط (بالفرق)', 'Projected misstatement (difference)', 'متوسط التحريف في العينة × عدد وحدات المجتمع', 'average misstatement per item × population items'),
        ('الحد الأعلى للتحريف', 'Upper misstatement limit', 'التحريف المُسقَط + بدل مخاطر العينة', 'projected misstatement + sampling risk allowance'),
        ('قاعدة القبول', 'Acceptance rule', 'الحد الأعلى ≤ المبلغ المقبول للتحريف', 'upper limit ≤ tolerable misstatement'),
        ('عينة الإسناد (الخصائص)', 'Attribute sampling', 'معدل الانحراف المتوقع + عامل الثقة = حجم العينة', 'expected deviation rate + confidence factor = sample size'),
    ]
    ar = tw(['الصيغة', 'الحساب'], [[a, c] for a, b, c, d in rows])
    en = tw(['Formula', 'Calculation'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٣) العينات والإسقاط', '3) Sampling and projection', ar, en))

    # D: internal audit planning
    rows = [
        ('الساعات المنتجة', 'Productive hours', 'الإجمالي − إجازات − إداري − تدريب', 'total − leave − administrative − training'),
        ('قدرة الفريق', 'Team capacity', 'عدد المراجعين × الساعات المنتجة', 'auditors × productive hours'),
        ('فجوة الخطة', 'Plan gap', 'ساعات الخطة − قدرة الفريق', 'plan hours − capacity'),
        ('نسبة التغطية', 'Coverage ratio', 'المخاطر العالية المغطاة ÷ إجمالي العالية', 'high risks covered ÷ total high risks'),
        ('تكلفة الساعة', 'Cost per hour', 'تكلفة الوظيفة السنوية ÷ الساعات المنتجة', 'annual function cost ÷ productive hours'),
        ('الاستغلال', 'Utilization', 'الساعات المشحونة على المهام ÷ الساعات المنتجة', 'hours charged to engagements ÷ productive hours'),
        ('الاحتياطي', 'Contingency', '٣–٥٪ من الساعات المتاحة تُخصم قبل التوزيع', '3–5% of available hours, deducted before allocation'),
        ('انحراف المهمة', 'Engagement variance', '(الساعات الفعلية − المخططة) ÷ المخططة', '(actual − budgeted) ÷ budgeted'),
        ('نسبة إنجاز الخطة', 'Plan completion', 'المهام المنفذة ÷ المهام المخططة', 'engagements delivered ÷ planned'),
    ]
    ar = tw(['الصيغة', 'الحساب'], [[a, c] for a, b, c, d in rows])
    en = tw(['Formula', 'Calculation'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٤) تخطيط الموارد والخطة', '4) Resourcing and the plan', ar, en))

    # E: reporting and follow-up
    rows = [
        ('النتيجة', 'A finding', 'معيار + حالة + سبب + أثر', 'criteria + condition + cause + effect'),
        ('الأثر المقاس', 'Measured effect', 'القيمة المعرضة × نسبة الحالات المخالفة', 'value at risk × proportion of non-compliant cases'),
        ('نسبة الإغلاق', 'Closure rate', 'التوصيات المغلقة ÷ المستحقة', 'closed ÷ due'),
        ('متوسط زمن الإغلاق', 'Average closure time', 'مجموع أيام الإغلاق ÷ عدد المغلقة', 'total closure days ÷ number closed'),
        ('نسبة التأخر', 'Overdue rate', 'المتأخرة ÷ إجمالي المفتوحة', 'overdue ÷ total open'),
        ('ساعات التحقق', 'Verification hours', 'عدد التوصيات × متوسط زمن التحقق', 'items × average verification time'),
        ('زمن الدورة', 'Cycle time', 'تاريخ التقرير − بدء التخطيط', 'report date − planning start'),
    ]
    ar = tw(['القاعدة', 'الحساب'], [[a, c] for a, b, c, d in rows])
    en = tw(['Rule', 'Calculation'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٥) التقارير والمتابعة', '5) Reporting and follow-up', ar, en))

    # F: value
    rows = [
        ('القيمة مقابل التكلفة', 'Value for cost', 'الأثر المسند ÷ تكلفة الوظيفة', 'attributable impact ÷ function cost'),
        ('نسبة تنفيذ التوصيات', 'Implementation rate', 'المنفذة ÷ المستحقة', 'implemented ÷ due'),
        ('نسبة المطابقة', 'Conformance rate', 'المتطلبات المطابقة ÷ الإجمالي', 'conforming requirements ÷ total'),
        ('نسبة المؤشرات المحققة', 'Measures met', 'المحقق ÷ الإجمالي', 'met ÷ total'),
        ('المخاطر الموزونة', 'Risk score', 'الاحتمال × الأثر × معامل السرعة', 'likelihood × impact × velocity factor'),
        ('الخسارة المتوقعة', 'Expected loss', 'الاحتمال × قيمة الأثر', 'probability × impact value'),
    ]
    ar = tw(['الصيغة', 'الحساب'], [[a, c] for a, b, c, d in rows])
    en = tw(['Formula', 'Calculation'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٦) القيمة والأداء والمخاطر', '6) Value, performance and risk', ar, en))

    # G: financial management (Part 3)
    rows = [
        ('صافي القيمة الحالية', 'Net present value', 'NPV = Σ التدفق ÷ (١+ر)^ن − الاستثمار', 'NPV = Σ CF ÷ (1+r)^n − investment'),
        ('معدل العائد الداخلي', 'Internal rate of return', 'معدل الخصم الذي يجعل NPV = صفر', 'the discount rate where NPV = 0'),
        ('فترة الاسترداد', 'Payback period', 'الاستثمار ÷ التدفق السنوي (إذا كان ثابتًا)', 'investment ÷ annual cash flow (if constant)'),
        ('العائد على الاستثمار', 'Return on investment', '(المنفعة − التكلفة) ÷ التكلفة', '(benefit − cost) ÷ cost'),
        ('متوسط تكلفة رأس المال', 'WACC', '(وزن الدين × تكلفة الدين بعد الضريبة) + (وزن الملكية × تكلفة الملكية)', '(debt weight × after-tax cost of debt) + (equity weight × cost of equity)'),
        ('نقطة التعادل', 'Break-even', 'التكاليف الثابتة ÷ (السعر − التكلفة المتغيرة للوحدة)', 'fixed costs ÷ (price − variable cost per unit)'),
        ('الكمية الاقتصادية للطلب', 'EOQ', 'الجذر التربيعي لـ(٢ × الطلب السنوي × تكلفة الطلب ÷ تكلفة الاحتفاظ للوحدة)', '√(2 × annual demand × order cost ÷ holding cost per unit)'),
        ('نسبة السيولة الجارية', 'Current ratio', 'الأصول المتداولة ÷ الالتزامات المتداولة', 'current assets ÷ current liabilities'),
        ('النسبة السريعة', 'Quick ratio', '(الأصول المتداولة − المخزون) ÷ الالتزامات المتداولة', '(current assets − inventory) ÷ current liabilities'),
        ('هامش الربح الإجمالي', 'Gross margin', '(الإيراد − تكلفة المبيعات) ÷ الإيراد', '(revenue − cost of sales) ÷ revenue'),
    ]
    ar = tw(['الصيغة', 'الحساب'], [[a, c] for a, b, c, d in rows])
    en = tw(['Formula', 'Calculation'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٧) الإدارة المالية (الجزء الثالث)', '7) Financial management (Part 3)', ar, en))

    # H: decision rules
    rows = [
        ('ترتيب المخاطر في الخطة', 'Plan risk ranking', 'الاحتمال والأثر والسرعة ونضج الرقابة والتغير والتعقيد والامتثال', 'likelihood, impact, velocity, control maturity, change, complexity, compliance'),
        ('قبول مخاطرة', 'Risk acceptance', 'مستوى مخوّل + داخل الشهية + موثق + محدد المدة + مبلَّغ للمجلس', 'authorized level + within appetite + documented + time-bound + reported to the board'),
        ('إغلاق توصية', 'Closing an action', 'دليل تنفيذ تم التحقق منه', 'verified evidence of implementation'),
        ('تأجيل نتيجة جوهرية', 'Deferring a finding', 'يُرفض ويُوثّق ويُبلَّغ', 'refused, documented and reported'),
        ('قبول الاعتماد على طرف آخر', 'Reliance on others', 'تقييم الكفاءة والموضوعية والنطاق + توثيق الأساس', 'assess competence, objectivity and scope + document the basis'),
        ('تصعيد', 'Escalation', 'قيد نطاق، ضغط على النتيجة، مؤشر غش، تجاوز شهية', 'scope restriction, pressure on a result, fraud indicator, risk above appetite'),
    ]
    ar = tw(['القرار', 'القاعدة'], [[a, c] for a, b, c, d in rows])
    en = tw(['Decision', 'Rule'], [[b, d] for a, b, c, d in rows])
    body.append(sec('٨) قواعد القرار السريعة', '8) Quick decision rules', ar, en))

    body.append('<p class="fine"><span class="ar">ملاحظة: نسب الأهمية النسبية وأهمية الأداء هي ممارسة مهنية شائعة وليست نصًا في المعايير، ويجب أن تُوثّق وتُبرَّر لكل مهمة. المعايير تحدد المبدأ لا النسبة.</span>'
                '<span class="en">Note: materiality and performance materiality percentages are common professional practice, not text in the Standards; each engagement documents and justifies its own judgment. The Standards set the principle, not the percentage.</span></p>')
    open(os.path.join(ROOT, 'formulas.html'), 'w', encoding='utf-8').write(
        B.page('الصيغ والمعادلات الشاملة — إتقان CIA',
               'كل معادلات CIA في صفحة واحدة: مخاطر التدقيق، الأهمية النسبية، العينات، الإسقاط، الموارد، المتابعة، القيمة، والمالية.',
               SITE + '/formulas.html', ''.join(body)))
    print('formulas.html')
    pdf_from('formulas.html', 'formulas.pdf')

if __name__ == '__main__':
    gen_register()
    gen_formulas()
