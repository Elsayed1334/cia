# -*- coding: utf-8 -*-
"""صفحة الأسئلة الشائعة عن شهادة CIA + بيانات منظمة FAQPage."""
import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import make_extra as X

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

# (سؤال عربي، سؤال إنجليزي، جواب عربي (HTML)، جواب إنجليزي (HTML), نص الجواب للإنجليزية للبيانات المنظمة)
Q = [
 ("ما شهادة CIA ومن يمنحها؟",
  "What is the CIA and who awards it?",
  "شهادة المراجع الداخلي المعتمد (CIA) شهادة مهنية في المراجعة الداخلية تمنحها جمعية المراجعين الداخليين (IIA). تتكون من ثلاثة أجزاء كلها أسئلة اختيار من متعدد على الحاسب.",
  "The Certified Internal Auditor (CIA) is the professional internal audit credential awarded by The Institute of Internal Auditors (IIA). It has three parts, all multiple-choice on computer."),
 ("ما شروط الأهلية للشهادة؟",
  "What are the eligibility requirements?",
  "درجة ماجستير أو ما يعادلها مع سنة خبرة في المراجعة الداخلية، أو بكالوريوس مع سنتين. الخبرة تُحتسب في المراجعة الداخلية أو ضمان الجودة أو إدارة المخاطر أو الامتثال أو المراجعة الخارجية أو الضوابط الداخلية. حاملو شهادة IAP يحصلون على إعفاء من الجزء الأول مع خمس سنوات خبرة، منها سنتان في آخر ثلاث سنوات.",
  "A master’s degree or equivalent with one year of internal audit experience, or a bachelor’s degree with two years. Qualifying experience covers internal audit, quality assurance, risk management, compliance, external audit and internal control. Active IAP holders get a waiver for Part 1 with five years of experience, two of them in the last three years."),
 ("هل أستطيع التقدم للاختبار قبل إكمال سنوات الخبرة؟",
  "Can I sit the exam before completing the experience?",
  "نعم. يمكنك التقدم للاختبار قبل استكمال الخبرة، ثم توثيق الخبرة في نظام CCMS بعد النجاح في الأجزاء الثلاثة. الشهادة لا تُمنح قبل التحقق من الخبرة.",
  "Yes. You can sit the exam before completing the experience, then verify the experience in CCMS after passing all three parts. The certification is not granted before that verification."),
 ("كم رسوم الطلب ورسوم كل جزء؟",
  "What are the application and part fees?",
  "رسم طلب CIA: ١٢٠ دولارًا للأعضاء و٢٤٠ لغير الأعضاء. الجزء الأول: ٣١٠ دولارات للأعضاء و٤٤٥ لغير الأعضاء. الجزء الثاني: ٢٨٠ و٤١٥. الجزء الثالث: ٢٨٠ و٤١٥. رسم إعادة الجدولة ٧٥ دولارًا، وتمديد أهلية البرنامج ١٢ شهرًا ٢٧٥ دولارًا، وتجديد الشهادة ٣٠ دولارًا للأعضاء و١٢٠ لغير الأعضاء.",
  "The CIA application fee is USD 120 for members and 240 for non-members. Part 1 is USD 310 member and 445 non-member; Part 2 is 280 and 415; Part 3 is 280 and 415. Rescheduling costs USD 75, a 12-month program eligibility extension USD 275, and renewal USD 30 for members and 120 for non-members."),
 ("هل هذه الرسوم ثابتة؟",
  "Are these fees stable?",
  "لا. أعلنت IIA أن الرسوم ستتغير بدءًا من ٤ يناير ٢٠٢٧، والأرقام أعلاه هي المنشورة على موقعها في ٢٥ ديسمبر ٢٠٢٦. راجع صفحة الرسوم الرسمية قبل الدفع.",
  "No. The IIA says pricing changes from 4 January 2027; the figures above are what its site published on 25 December 2026. Check the official pricing page before paying."),
 ("ما مدة صلاحية الطلب وتسجيل الجزء؟",
  "How long do the application and a part registration stay valid?",
  "بعد قبولك في البرنامج لديك ثلاث سنوات لاستكمال متطلبات الأهلية والنجاح في الأجزاء الثلاثة. بعد دفع رسم الجزء يكون التسجيل صالحًا ١٨٠ يومًا لحجز الموعد والحضور. وبعد دفع رسم الطلب لديك ٩٠ يومًا لإكمال ملف الطلب.",
  "Once accepted into the programme you have three years to complete eligibility requirements and pass all three parts. After paying a part fee the registration is valid for 180 days to schedule and sit. After paying the application fee you have 90 days to complete the application file."),
 ("هل توجد نوافذ اختبار ثابتة؟",
  "Are there fixed testing windows?",
  "في المسار العادي لا توجد نوافذ ثابتة: بعد دفع رسم الجزء تختار الموعد خلال ١٨٠ يومًا في مركز Pearson VUE أو عبر الاختبار المراقب عن بُعد. أما مسارات امتحان التحدي (مثل حاملي CPA أو CA أو CISA) فتذكر IIA لها نوافذ في فبراير ويونيو وسبتمبر ونوفمبر.",
  "On the standard path there are no fixed windows: after paying a part fee you choose a date within 180 days at a Pearson VUE centre or online proctored. The challenge pathways (for example CPA, CA or CISA holders) do list windows in February, June, September and November."),
 ("كم عدد الأسئلة وكم مدة كل جزء؟",
  "How many questions and how long is each part?",
  "الجزء الأول ١٢٥ سؤالًا في ١٥٠ دقيقة، والجزء الثاني ١٠٠ سؤال في ١٢٠ دقيقة، والجزء الثالث ١٠٠ سؤال في ١٢٠ دقيقة. كل الأسئلة اختيار من متعدد ولا توجد أسئلة مقالية.",
  "Part 1 is 125 questions in 150 minutes, Part 2 is 100 questions in 120 minutes and Part 3 is 100 questions in 120 minutes. All questions are multiple-choice; there are no essays."),
 ("ما درجة النجاح؟",
  "What is the passing score?",
  "تُحوَّل الدرجة الخام إلى مقياس من ٢٥٠ إلى ٧٥٠، والنجاح ٦٠٠ أو أعلى في كل جزء. الدرجات لا تُجمع بين الأجزاء، وتقرير الجزء الراسب يوضح المجالات التي تحتاج تحسينًا.",
  "The raw score is converted to a scale of 250 to 750 and 600 or higher passes each part. Scores do not carry between parts, and a failed score report lists the domains needing improvement."),
 ("هل أستطيع إعادة جزء رسبت فيه؟",
  "Can I retake a part I failed?",
  "نعم، بعد تسجيل جديد ودفع الرسم. أقرب موعد متاح لإعادة الاختبار بعد ٦٠ يومًا من تاريخ آخر محاولة.",
  "Yes, with a new registration and fee. The earliest appointment to retake is 60 days after the date you last sat that part."),
 ("هل أستطيع إعادة جزء نجحت فيه؟",
  "Can I retake a part I already passed?",
  "لا، إلا إذا انتهت مدة صلاحية برنامجك. عندها يعاد الاختبار بعد ٦٠ يومًا من آخر محاولة.",
  "No, unless your programme window has expired. In that case you can sit again 60 days after your last attempt."),
 ("هل يجب أن أقدم الأجزاء بالترتيب؟",
  "Must I take the parts in order?",
  "لا. يمكنك التقدم لأي جزء في أي وقت وبأي ترتيب، بشرط النجاح في الأجزاء الثلاثة داخل مدة البرنامج.",
  "No. You can sit any part at any time and in any order, provided you pass all three within the programme window."),
 ("هل الاختبار متاح بالعربية؟",
  "Is the exam available in Arabic?",
  "نعم. الاختبار بالعربية متاح على مخطط ٢٠١٩ حتى ٢٧ ديسمبر ٢٠٢٦، وينتقل إلى مخطط ٢٠٢٥ في ٢٨ ديسمبر ٢٠٢٦. هذا الموقع مبني على مخطط ٢٠٢٥، وهو ما سيُختبر بالعربية من ذلك التاريخ.",
  "Yes. The Arabic exam is available on the 2019 syllabus through 27 December 2026 and moves to the 2025 syllabus on 28 December 2026. This site follows the 2025 syllabus, which is what the Arabic exam will test from that date."),
 ("ما الفرق بين مخطط ٢٠١٩ ومخطط ٢٠٢٥؟",
  "How do the 2019 and 2025 syllabi differ?",
  "مخطط ٢٠٢٥ أعاد تسمية الأجزاء الثلاثة وتوزيع المجالات، وجاء مواءمًا للمعايير العالمية للمراجعة الداخلية السارية من يناير ٢٠٢٥. الأجزاء الثلاثة تبقى كلها اختيار من متعدد بنفس عدد الأسئلة والوقت.",
  "The 2025 syllabus renames the three parts and reshapes the domains, aligned with the Global Internal Audit Standards effective January 2025. The three parts remain multiple-choice with the same question counts and timings."),
 ("هل الأسئلة في الموقع من أسئلة الامتحان الحقيقية؟",
  "Are the questions on this site real exam questions?",
  "لا. كل الأسئلة في هذا الموقع من تأليفنا على أساس المنهج الرسمي، ولا ننشر أسئلة امتحان مسربة ولا مواد محمية الحقوق. الهدف فهم القواعد لا حفظ الأسئلة.",
  "No. Every question here is written by us from the official syllabi; we publish no leaked exam questions and no copyrighted material. The aim is understanding the rules, not memorising questions."),
 ("كيف أستخدم الموقع في المذاكرة؟",
  "How should I use the site to study?",
  "ابدأ من خطة المذاكرة، ثم اقرأ موضوعًا واحدًا في الجلسة، وحل أسئلة الفصل، ثم اختبر نفسك بعشرة أسئلة سريعة أو بمحاكي كامل بالوقت، وتابع النتيجة في صفحة تقدمي. أعد الموضوع إذا كانت دقتك أقل من ٧٥٪.",
  "Start with the study plan, read one topic per session, answer the chapter questions, then test yourself with the ten-question quick quiz or a full timed mock, and track the score on the progress page. Revisit a topic when your accuracy is below 75%."),
 ("هل المحاكي مطابق للامتحان الحقيقي؟",
  "Does the mock exam match the real one?",
  "المحاكي يستخدم نفس عدد الأسئلة والوقت لكل جزء ونفس أسلوب التنقل والإشارات والمراجعة، لكنه تدريب من إعدادنا وليس اختبارًا رسميًا. النتيجة مؤشر على جاهزيتك لا ضمان.",
  "The mock uses the same question count and timing per part and the same navigation, flagging and review pattern, but it is our own practice material and not an official exam. The score indicates readiness; it is not a guarantee."),
 ("هل أحتاج عضوية IIA؟",
  "Do I need IIA membership?",
  "العضوية اختيارية، لكن رسوم الطلب والأجزاء والتجديد أقل للأعضاء، وقد تكون هناك مزايا إضافية. احسب الفرق قبل التسجيل: وفر الأجزاء الثلاثة وحدها يتجاوز فرق الاشتراك في معظم الحالات.",
  "Membership is optional, but application, part and renewal fees are lower for members and there may be added benefits. Do the arithmetic before registering: the saving on the three parts alone usually exceeds the membership cost."),
 ("ماذا يحدث إذا غبت عن موعدي؟",
  "What happens if I miss my appointment?",
  "الغياب يُسجل No-Show ويُفقد رسم التسجيل بلا استرداد، وتحتاج تسجيلًا جديدًا ودفعًا جديدًا. إن احتجت تغيير الموعد مسبقًا فإعادة الجدولة متاحة برسم ٧٥ دولارًا.",
  "A no-show is recorded, the registration fee is forfeited with no refund, and you need a new registration and payment. If you need to change the date in advance, rescheduling costs USD 75."),
 ("كيف أُجدد الشهادة بعد الحصول عليها؟",
  "How do I renew the certification afterwards?",
  "التجديد سنوي: ٣٠ دولارًا للأعضاء و١٢٠ لغير الأعضاء، مع استيفاء متطلبات التعليم المهني المستمر التي تحددها IIA. تفاصيل الساعات وشروط الإبلاغ على موقع IIA.",
  "Renewal is annual: USD 30 for members and 120 for non-members, along with the continuing professional education requirements the IIA sets. Hour requirements and reporting rules are on the IIA site."),
 ("هل محتوى الموقع مترجم من مواد IIA أو غيرها؟",
  "Is the site content translated from IIA or other publishers’ material?",
  "لا. المحتوى من تأليفنا ومبني على المناهج الرسمية المعلنة، مع الإشارة إلى المصدر عند ذكر رقم رسمي. لا ننسخ مواد IIA أو Gleim أو Becker أو Wiley أو Surgent ولا نعيد نشرها.",
  "No. The content is written by us from the published syllabi, with sources cited whenever an official figure appears. We do not copy or republish material from the IIA, Gleim, Becker, Wiley or Surgent."),
 ("هل يمكن الاعتماد على أرقام الموقع في القرار؟",
  "Can I rely on the site’s figures for a decision?",
  "الأرقام الرسمية في صفحات الرسوم والامتحان منقولة من موقع IIA ومؤرخة بتاريخ التحقق، لكنها تتغير. قبل أي دفع راجع صفحة الرسوم على theiia.org أو نظام CCMS، فهي المرجع النهائي.",
  "The official figures on the fees and exam pages are taken from the IIA site and dated when verified, but they change. Before paying anything, check the pricing page on theiia.org or CCMS, which are the final authority."),
]

def gen_faq():
    body = []
    body.append('<h1><span class="ar">الأسئلة الشائعة عن شهادة CIA</span><span class="en">CIA frequently asked questions</span></h1>')
    body.append('<p class="sub"><span class="ar">أجوبة مباشرة عن الأهلية والرسوم والمواعيد والدرجات واللغة العربية وإعادة الاختبار، بلا حشو. الأرقام الرسمية منقولة من موقع IIA في ٢٥ ديسمبر ٢٠٢٦.</span>'
                '<span class="en">Direct answers on eligibility, fees, dates, scores, the Arabic exam and retakes. Official figures are taken from the IIA site on 25 December 2026.</span></p>')
    body.append('<div class="chips">' + ''.join(
        '<a class="chip" href="#f%d">%d</a>' % (i, i) for i in range(1, len(Q) + 1)) +
        '<a class="chip" href="pdfs/faq.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>')
    for i, (qa, qe, aa, ae) in enumerate(Q, 1):
        body.append('<section class="sec" id="f%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                    '<div class="ar"><p>%s</p></div><div class="en"><p>%s</p></div></section>' % (i, esc(qa), esc(qe), aa, ae))
    body.append('<div class="note"><span class="ar">لم تجد سؤالك؟ راجع <a href="register.html">صفحة الرسوم والتسجيل</a> و<a href="exams.html">صفحة الامتحان</a>، أو ابدأ من <a href="plan.html">خطة المذاكرة</a>.</span>'
                '<span class="en">Question not here? See the <a href="register.html">fees and registration page</a> and the <a href="exams.html">exam page</a>, or start with the <a href="plan.html">study plan</a>.</span></div>')
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": qe,
            "acceptedAnswer": {"@type": "Answer", "text": ae}
        } for (qa, qe, aa, ae) in Q]
    }
    body.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    out = B.page('الأسئلة الشائعة عن شهادة CIA — إتقان CIA',
                 'أجوبة عن أشهر أسئلة شهادة المراجع الداخلي المعتمد CIA: الأهلية، الرسوم، المواعيد، درجة النجاح، الاختبار بالعربية، وإعادة الاختبار.',
                 SITE + '/faq.html', ''.join(body))
    p = os.path.join(ROOT, 'faq.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('faq.html', os.path.getsize(p), 'questions', len(Q))
    X.pdf_from('faq.html', 'faq.pdf')

if __name__ == '__main__':
    gen_faq()
