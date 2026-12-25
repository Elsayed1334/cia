# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الإشراف على الفريق والتواصل مع أصحاب المصلحة'
ar['sub'] = ('الجزء الثاني · القسم ج — الإشراف في كل مراحل المهمة (التخطيط وتوزيع العمل ومراجعة أوراق العمل '
             'وتقييم الأداء)، والتواصل الفعال أثناء التخطيط والعمل الميداني والتقرير، '
             'وحالات التصعيد وأصحاب المصلحة المعنيون (المعايير 11.1 و11.2 و12.3).')

ar['tree'] = [
 {'t': 'الإشراف', 'kids': [
   'يبدأ من التخطيط لا من المراجعة النهائية',
   'توزيع العمل حسب الكفاءة والوقت',
   'مراجعة أوراق العمل والاستنتاجات',
   'تقييم أداء المراجعين وتطويرهم']},
 {'t': 'التواصل', 'kids': [
   'رسمي وغير رسمي',
   'مكتوب وشفهي',
   'أثناء التخطيط والعمل والتقرير',
   'مع الإدارة والمجلس والأطراف الخارجية']},
 {'t': 'التصعيد', 'kids': [
   'تأخير جوهري أو قيد وصول',
   'ضغط لتغيير النتيجة',
   'مخالفة قانونية محتملة',
   'خطر يتجاوز الشهية']},
 {'t': 'أصحاب المصلحة', 'kids': [
   'مالك العملية والإدارة العليا',
   'لجنة المراجعة',
   'مقدم التأكيد الآخر',
   'الأطراف الخارجية عند اللزوم']},
]

s1 = [
 {'type':'p','t':'الإشراف ليس توقيعًا على التقرير في النهاية، بل عملية تبدأ قبل بدء العمل: من ينفّذ ماذا، بأي كفاءة، وكيف ستُراجع النتائج. الفريق غير المشرف عليه ينتج أوراق عمل كثيرة واستنتاجًا ضعيفًا، لأن أحدًا لم يسأل في الوقت المناسب: «لماذا هذا الدليل كافٍ؟».'},
 {'type':'p','t':'والتواصل ليس إبلاغ النتيجة في النهاية، بل إدارة التوقعات طوال المهمة: ما النطاق، ومتى ستصل النتائج، وما العوائق. أكثر الشكاوى من الإدارة لا تكون عن وجود ملاحظة، بل عن مفاجأة: «لم نكن نعرف أنكم تفحصون هذا».'},
 {'type':'note','t':'قاعدة: الإشراف يمنع الخطأ قبل حدوثه، والتواصل يمنع المفاجأة بعد حدوثه. وكلاهما مسؤولية قائد المهمة لا خيارًا.'},
]

s2 = [
 {'type':'h','t':'١) الإشراف في كل مرحلة'},
 {'type':'table','title':'المرحلة وما يُشرف عليه',
  'head':['المرحلة','ما يُشرف عليه'],
  'rows':[
   ['التخطيط','ملاءمة الأهداف والنطاق والمعايير وتقييم المخاطر'],
   ['البرنامج','كفاية الإجراءات والأدلة وملاءمتها للمخاطر'],
   ['العمل الميداني','تنفيذ الإجراءات وجودة الأدلة والالتزام بالوقت'],
   ['أوراق العمل','الاكتمال والمرجعية والتوثيق'],
   ['الاستنتاج','اتساق النتائج مع الدليل وموازنة الصياغة'],
   ['التقرير','الدقة والوضوح والتوصيات القابلة للتنفيذ']]},
 {'type':'h','t':'٢) توزيع العمل وتقييم الأداء'},
 {'type':'p','t':'توزيع العمل يتبع الكفاءة لا التوفر: مهمة تقنية تحتاج مراجعًا مؤهلًا أو خبيرًا. ويتبع أيضًا التطوير: إعطاء المراجع الجديد مهامًا متدرجة مع إشراف مباشر. تقييم الأداء يكون على معايير واضحة: جودة الأوراق، دقة الاستنتاجات، الالتزام بالوقت، والتواصل مع الإدارة.'},
 {'type':'p','t':'الإشراف الفعال يخصص وقتًا محددًا للمراجعة، لا «ما تبقى من الوقت». مراجعة ١٠٠٪ من أوراق العمل في مهمة صغيرة ممكنة، وفي مهمة كبيرة تُستخدم مراجعة مخاطر: كل الأوراق الحرجة، وعينة من الباقي.'},
 {'type':'h','t':'٣) التواصل: من وماذا ومتى'},
 {'type':'table','title':'المرحلة والرسالة الأساسية',
  'head':['المرحلة','الرسالة','الجمهور'],
  'rows':[
   ['التخطيط','نطاق المهمة وتوقيتها والمطلوب من الإدارة','مالك العملية'],
   ['العمل الميداني','تقدم العمل والعوائق والنتائج الأولية','مالك العملية والمدير التنفيذي'],
   ['قبل التقرير','مناقشة النتائج والتحقق من الدقة','مالك العملية'],
   ['التقرير','النتائج والتوصيات والاستنتاج','الإدارة العليا ولجنة المراجعة'],
   ['المتابعة','حالة تنفيذ التوصيات','الإدارة ولجنة المراجعة']]},
 {'type':'h','t':'٤) حالات التصعيد'},
 {'type':'ul','items':[
   'قيد على الوصول أو النطاق لم يُحل مع مالك العملية.',
   'تأخير جوهري يهدد موعد التقرير أو التغطية.',
   'ضغط لتغيير نتيجة أو تأجيلها.',
   'مؤشر مخالفة قانونية أو غش.',
   'خطر يتجاوز الشهية ولم يُعالج.',
   'خلاف على معيار التقييم لا يمكن حله مع الإدارة.']},
 {'type':'p','t':'التصعيد ليس تصعيدًا في كل خلاف؛ هو للأمور التي تخرج عن سلطة مالك العملية أو تمس النزاهة أو التغطية. ويُوثّق التصعيد: الموضوع، ومن أُبلغ، ومتى، وما تقرر.'},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُعطى موقف تواصل ويُطلب الإجراء. الترتيب: هل المعلومة جوهرية؟ هل صاحب العملية قادر على المعالجة؟ هل هناك مساس بالنزاهة أو التغطية؟ ثم: تواصل مع المالك أولًا، وتصعيد عند تجاوز حدوده أو عند تهديد النزاهة.'},
 {'type':'table','title':'الموقف والإجراء',
  'head':['الموقف','الإجراء'],
  'rows':[
   ['رفض مالك العملية تقديم مستند','توثيق الطلب والرفض ثم إبلاغ المدير التنفيذي'],
   ['نتيجة أولية جوهرية','مناقشة أولية مع المالك قبل التقرير للتأكد من الدقة'],
   ['طلب تأجيل التقرير','تقدير الأثر وقرار موثق'],
   ['اكتشاف مؤشر غش','توثيق وحفظ دليل وإبلاغ فوري للمدير التنفيذي'],
   ['قيد وصول من الإدارة العليا','إبلاغ لجنة المراجعة']]},
 {'type':'p','t':'ملاحظة عملية: التواصل المبكر يقلل الاعتراضات المتأخرة. الإدارة التي تعرف النتيجة أثناء العمل تناقشها، والتي تفاجأ بها في التقرير تعترض على الصياغة لا على الجوهر.'},
]

s4 = [
 {'type':'p','t':'مهمة مراجعة مخزون: فريق من ثلاثة، أحدهم جديد. البرنامج ١٤٠ ساعة، والتقرير مستحق بعد ٦ أسابيع. في الأسبوع الثالث رفض مدير المستودع تقديم سجلات الجرد الدورية، وقال إنها «سرية».'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','التحليل','القرار'],
  'rows':[
   ['رفض تقديم السجلات','قيد نطاق','توثيق الطلب والرفض وإبلاغ المدير التنفيذي خلال يوم'],
   ['المراجع الجديد','كفاءة وإشراف','إشراف مباشر ومراجعة ١٠٠٪ لأوراقه'],
   ['مدة ٦ أسابيع','إدارة وقت','جدول مراجعة أسبوعي مع المشرف'],
   ['قيد لم يُحل في أسبوع','تصعيد','إبلاغ لجنة المراجعة وإعادة تقدير التغطية']]},
 {'type':'calc','title':'أثر القيد والتأخير',
  'lines':[
   ['البرنامج الأصلي','١٤٠ ساعة'],
   ['ساعات اختبار الجرد المخططة','٦٠ ساعة'],
   ['ساعات ممكنة بلا السجلات','٣٥ ساعة'],
   ['تغطية مخاطر الجرد','٥٨٪ من المخطط'],
   ['أسبوع تأخير إضافي','+١٠ ساعات إدارة وتواصل'],
   ['القرار','إصدار تقرير بحدود واضحة إذا لم يُحل القيد في ٥ أيام']]},
 {'type':'note','t':'التوثيق هنا هو ما يحمي المراجع: الطلب والرفض والتاريخ والجهة المبلغة. بدونه يصبح القيد «لم نتحقق» بلا تفسير.'},
]

s5 = [
 {'type':'ul','items':[
   'الإشراف يبدأ من التخطيط وينتهي بمراجعة التقرير.',
   'توزيع العمل حسب الكفاءة والتطوير لا حسب التوفر.',
   'مراجعة مخاطر عند كبر حجم المهمة.',
   'التواصل في كل مرحلة يمنع المفاجأة.',
   'التصعيد للحالات الخارجة عن سلطة المالك أو الماسة بالنزاهة.',
   'كل تصعيد يُوثّق: الموضوع والجهة والتاريخ والقرار.']},
 {'type':'note','t':'أخطاء شائعة: مراجعة الأوراق في نهاية المهمة فقط؛ ترك المراجع الجديد بلا إشراف؛ تأجيل التواصل حتى التقرير؛ وتصعيد كل خلاف أو عدم تصعيد أي شيء.'},
]

s6 = [
 {'type':'p','t':'الإشراف يضمن جودة العمل في كل مرحلة، والتواصل يضمن فهم النطاق والنتائج وعدم المفاجأة. والتصعيد مسار محدد للحالات التي تتجاوز سلطة مالك العملية أو تمس النزاهة، ويُوثّق دائمًا.'},
 {'type':'ul','items':[
   'الإشراف وقائي لا تصحيحي.',
   'التوزيع حسب الكفاءة.',
   'التواصل المبكر يقلل الاعتراض.',
   'التصعيد للحالات الجوهرية فقط.',
   'التوثيق شرط المساءلة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['متى يُشرف المشرف؟','في التخطيط والتنفيذ والمراجعة والتقرير'],
   ['كيف يُوزّع العمل؟','حسب الكفاءة واحتياج التطوير'],
   ['كم تُراجع من الأوراق؟','الكل في المهام الصغيرة، ومخاطر في الكبيرة'],
   ['متى يُصعّد؟','قيد نطاق، ضغط على النتيجة، مؤشر غش، تجاوز شهية'],
   ['ماذا يُوثّق في التصعيد؟','الموضوع والجهة والتاريخ والقرار']]},
]

ar['mcq'] = [
 {'q':'متى يبدأ الإشراف على المهمة؟',
  'opts':['عند كتابة التقرير',
          'من مرحلة التخطيط وقبل بدء العمل',
          'بعد اكتشاف أول خطأ',
          'عند طلب الإدارة'],
  'a':1,
  'why':'الإشراف وقائي يبدأ بالتخطيط: الأهداف والنطاق والبرنامج وتوزيع العمل، لا في نهاية المهمة.'},
 {'q':'كيف يُوزّع العمل داخل الفريق؟',
  'opts':['بالتساوي دائمًا',
          'حسب الكفاءة واحتياج التطوير مع إشراف مناسب',
          'حسب الأقدمية فقط',
          'حسب رغبة الإدارة'],
  'a':1,
  'why':'التوزيع يتبع الكفاءة لضمان جودة العمل، ويوازن التطوير بإشراف مباشر للمراجعين الجدد.'},
 {'q':'رفض مدير المستودع تقديم سجلات الجرد. ما الإجراء الصحيح؟',
  'opts':['إلغاء المهمة',
          'توثيق الطلب والرفض وإبلاغ المدير التنفيذي ثم التصعيد عند عدم الحل',
          'الاستمرار بلا ذكر القيد',
          'إبلاغ الجهة التنظيمية فورًا'],
  'a':1,
  'why':'قيد النطاق يُوثّق ويُبلَّغ للمستوى المناسب. الاستمرار بلا ذكر يضلل، والإلغاء الفوري مبالغة قبل استنفاد المسار.'},
 {'q':'ما أفضل توقيت لمناقشة نتيجة جوهرية مع مالك العملية؟',
  'opts':['بعد إصدار التقرير',
          'قبل التقرير للتحقق من دقة الوقائع والاستماع للتفسير',
          'في اجتماع المجلس',
          'لا تُناقش أبدًا'],
  'a':1,
  'why':'المناقشة قبل التقرير تتحقق من دقة الوقائع وتتيح تفسيرًا قد يعدّل الصياغة، وتمنع الاعتراض المتأخر.'},
 {'q':'ما الذي يجب أن يُوثّق عند التصعيد؟',
  'opts':['اسم المراجع فقط',
          'الموضوع والجهة المبلغة والتاريخ والقرار',
          'التكلفة فقط',
          'رأي الإدارة'],
  'a':1,
  'why':'التوثيق الكامل يجعل التصعيد قابلًا للتتبع ويحمي المراجع عند المساءلة لاحقًا.'},
 {'q':'متى تكون المراجعة الإشرافية لعينة من أوراق العمل مقبولة؟',
  'opts':['دائمًا',
          'في المهام الكبيرة، بمراجعة كل الأوراق الحرجة وعينة من الباقي',
          'عندما لا يوجد وقت',
          'عندما يكون الفريق خبيرًا'],
  'a':1,
  'why':'في المهام الكبيرة تُستخدم مراجعة مخاطر: كل الأوراق الحرجة ثم عينة، لضمان الجودة دون استهلاك غير مبرر.'},
 {'q':'طلب المدير المالي تأجيل نتيجة جوهرية إلى الربع القادم. ما التصنيف؟',
  'opts':['إدارة وقت عادية',
          'ضغط على النزاهة يستدعي توثيقًا وتصعيدًا',
          'قرار إداري مقبول',
          'مسألة صياغة'],
  'a':1,
  'why':'تأجيل نتيجة جوهرية يمس النزاهة والاستقلالية، ويحتاج توثيق الطلب وإبلاغ المستوى المخوّل (المجلس عند اللزوم).'},
 {'q':'ما أثر التواصل المبكر مع الإدارة على المهمة؟',
  'opts':['يطيل المهمة',
          'يقلل الاعتراضات المتأخرة ويحسن دقة النتائج',
          'يقلل الاستقلالية',
          'لا أثر'],
  'a':1,
  'why':'التواصل المبكر يوضح النطاق ويسمح بالتحقق من الوقائع، فيقلل الاعتراض على الصياغة ويحسّن دقة التقرير.'},
]

en = {}
en['title'] = 'Supervising the team and communicating with stakeholders'
en['sub'] = ('Part 2 · Section C — supervision across the engagement (planning, assigning work, reviewing workpapers '
             'and conclusions, evaluating performance) and effective communication during planning, fieldwork and '
             'reporting, with escalation cases and the relevant stakeholders (Standards 11.1, 11.2 and 12.3).')

en['tree'] = [
 {'t': 'Supervision', 'kids': [
   'Starts at planning, not at final review',
   'Assign work by competence and time',
   'Review workpapers and conclusions',
   'Evaluate and develop auditors']},
 {'t': 'Communication', 'kids': [
   'Formal and informal',
   'Written and oral',
   'During planning, fieldwork and reporting',
   'With management, the board and external parties']},
 {'t': 'Escalation', 'kids': [
   'A material delay or access restriction',
   'Pressure to change a result',
   'A possible legal breach',
   'A risk above appetite']},
 {'t': 'Stakeholders', 'kids': [
   'Process owner and senior management',
   'Audit committee',
   'Other assurance providers',
   'External parties where required']},
]

en_s1 = [
 {'type':'p','t':'Supervision is not a signature on the report at the end; it is a process that starts before the work begins: who does what, with what competence, and how the results will be reviewed. An unsupervised team produces many workpapers and a weak conclusion, because nobody asked at the right time, “why is this evidence sufficient?”.'},
 {'type':'p','t':'Communication is not reporting the result at the end either; it is managing expectations throughout: what the scope is, when findings will arrive and what the obstacles are. Most management complaints are not about a finding existing but about a surprise: “we did not know you were looking at this”.'},
 {'type':'note','t':'Rule: supervision prevents the error before it happens, communication prevents the surprise after it happens. Both are the engagement lead’s responsibility, not an option.'},
]

en_s2 = [
 {'type':'h','t':'1) Supervision at every stage'},
 {'type':'table','title':'Stage and what is supervised',
  'head':['Stage','What is supervised'],
  'rows':[
   ['Planning','Suitability of objectives, scope, criteria and risk assessment'],
   ['Programme','Adequacy and relevance of procedures and evidence'],
   ['Fieldwork','Execution, evidence quality and time discipline'],
   ['Workpapers','Completeness, referencing and documentation'],
   ['Conclusion','Consistency with evidence and balanced wording'],
   ['Report','Accuracy, clarity and actionable recommendations']]},
 {'type':'h','t':'2) Assigning work and evaluating performance'},
 {'type':'p','t':'Work is assigned by competence, not availability: a technical engagement needs a qualified auditor or an expert. It is also assigned for development: a new auditor gets graded tasks with direct supervision. Performance is evaluated on clear criteria: workpaper quality, accuracy of conclusions, time discipline and communication with management.'},
 {'type':'p','t':'Effective supervision allocates defined review time, not “whatever is left”. Reviewing 100% of workpapers is possible on a small engagement; on a large one, risk-based review is used: all critical papers plus a sample of the rest.'},
 {'type':'h','t':'3) Communication: who, what and when'},
 {'type':'table','title':'Stage and the core message',
  'head':['Stage','Message','Audience'],
  'rows':[
   ['Planning','Scope, timing and what is needed from management','Process owner'],
   ['Fieldwork','Progress, obstacles and preliminary findings','Process owner and the CAE'],
   ['Before the report','Discuss findings and verify accuracy','Process owner'],
   ['Report','Findings, recommendations and conclusion','Senior management and the audit committee'],
   ['Follow-up','Status of recommendation implementation','Management and the audit committee']]},
 {'type':'h','t':'4) Escalation cases'},
 {'type':'ul','items':[
   'An access or scope restriction not resolved with the process owner.',
   'A material delay threatening the reporting date or coverage.',
   'Pressure to change or delay a result.',
   'An indicator of a legal breach or fraud.',
   'A risk above appetite left unaddressed.',
   'A disagreement on evaluation criteria that cannot be resolved with management.']},
 {'type':'p','t':'Escalation is not for every disagreement; it is for matters beyond the process owner’s authority or touching integrity or coverage. Escalation is documented: the matter, who was informed, when, and what was decided.'},
]

en_s3 = [
 {'type':'p','t':'Questions give a communication situation and ask for the action. The order: is the information significant, can the process owner resolve it, and does it touch integrity or coverage? Then: communicate with the owner first, and escalate when it exceeds their authority or threatens integrity.'},
 {'type':'table','title':'Situation and action',
  'head':['Situation','Action'],
  'rows':[
   ['The process owner refuses to provide a document','Document the request and refusal, then inform the CAE'],
   ['A significant preliminary finding','Discuss it with the owner before the report to verify accuracy'],
   ['A request to delay the report','Estimate the effect and obtain a documented decision'],
   ['An indicator of fraud','Document, preserve evidence and inform the CAE immediately'],
   ['An access restriction from senior management','Report to the audit committee']]},
 {'type':'p','t':'A practical note: early communication reduces late objections. Management that knows the finding during fieldwork discusses it; management surprised by the report objects to the wording rather than the substance.'},
]

en_s4 = [
 {'type':'p','t':'An inventory engagement: a team of three, one of them new. The programme is 140 hours and the report is due in six weeks. In week three the warehouse manager refused to provide the periodic count records, calling them “confidential”.'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['Records refused','A scope limitation','Document the request and refusal and inform the CAE within a day'],
   ['A new auditor','Competence and supervision','Direct supervision and 100% review of their papers'],
   ['Six weeks','Time management','A weekly review schedule with the supervisor'],
   ['Unresolved after a week','Escalation','Report to the audit committee and re-estimate coverage']]},
 {'type':'calc','title':'Effect of the restriction and the delay',
  'lines':[
   ['Original programme','140 hours'],
   ['Planned inventory testing hours','60 hours'],
   ['Possible hours without the records','35 hours'],
   ['Inventory risk coverage','58% of plan'],
   ['One extra week of delay','+10 hours of management and communication'],
   ['Decision','Issue a report with clear limits if the restriction is not resolved in five days']]},
 {'type':'note','t':'Documentation is what protects the auditor here: the request, the refusal, the date and the party informed. Without it the restriction becomes “we did not verify” with no explanation.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Supervision runs from planning to report review.',
   'Assign work by competence and development, not availability.',
   'Use risk-based review on large engagements.',
   'Communication at every stage prevents surprise.',
   'Escalate matters beyond the owner’s authority or touching integrity.',
   'Every escalation records matter, party, date and decision.']},
 {'type':'note','t':'Common mistakes: reviewing papers only at the end; leaving a new auditor unsupervised; postponing communication until the report; and escalating every disagreement or nothing at all.'},
]

en_s6 = [
 {'type':'p','t':'Supervision assures quality at every stage, and communication assures that scope and results are understood without surprise. Escalation is a defined route for matters beyond the process owner’s authority or touching integrity, and it is always documented.'},
 {'type':'ul','items':[
   'Supervision is preventive, not corrective.',
   'Assign by competence.',
   'Early communication reduces objection.',
   'Escalate only significant matters.',
   'Documentation is a condition of accountability.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['When does the supervisor act?','At planning, execution, review and reporting'],
   ['How is work assigned?','By competence and development need'],
   ['How much is reviewed?','All papers on small engagements; risk-based on large ones'],
   ['When is escalation required?','Scope restriction, pressure on a result, fraud indicator, risk above appetite'],
   ['What is recorded in an escalation?','Matter, party, date and decision']]},
]

en['mcq'] = [
 {'q':'When does supervision of an engagement begin?',
  'opts':['When the report is written',
          'At planning, before the work starts',
          'After the first error is found',
          'When management requests it'],
  'a':1,
  'why':'Supervision is preventive and begins with objectives, scope, programme and work assignment, not at the end.'},
 {'q':'How is work assigned within the team?',
  'opts':['Always equally',
          'By competence and development need, with appropriate supervision',
          'By seniority only',
          'By management preference'],
  'a':1,
  'why':'Assignment follows competence to protect quality and balances development with direct supervision for new auditors.'},
 {'q':'The warehouse manager refuses to provide count records. What is the right action?',
  'opts':['Cancel the engagement',
          'Document the request and refusal, inform the CAE, then escalate if unresolved',
          'Continue without mentioning the restriction',
          'Notify the regulator immediately'],
  'a':1,
  'why':'A scope restriction is documented and reported to the right level. Continuing silently misleads, and immediate cancellation is premature before the route is exhausted.'},
 {'q':'What is the best timing to discuss a significant finding with the process owner?',
  'opts':['After the report is issued',
          'Before the report, to verify facts and hear the explanation',
          'At the board meeting',
          'Never'],
  'a':1,
  'why':'Discussing before the report verifies facts and may refine wording, preventing late objections.'},
 {'q':'What must be documented in an escalation?',
  'opts':['Only the auditor’s name',
          'The matter, the party informed, the date and the decision',
          'Only the cost',
          'Management’s opinion'],
  'a':1,
  'why':'Complete documentation makes the escalation traceable and protects the auditor when accountability is later questioned.'},
 {'q':'When is sampling workpapers for supervisory review acceptable?',
  'opts':['Always',
          'On large engagements, reviewing all critical papers plus a sample of the rest',
          'When there is no time',
          'When the team is experienced'],
  'a':1,
  'why':'Large engagements use risk-based review: all critical papers and a sample of the remainder, ensuring quality without unjustified effort.'},
 {'q':'The CFO asks to defer a significant finding to next quarter. How is this classified?',
  'opts':['Normal time management',
          'Pressure on integrity requiring documentation and escalation',
          'An acceptable management decision',
          'A wording issue'],
  'a':1,
  'why':'Deferring a significant finding touches integrity and independence and requires documenting the request and informing the authority, the board where needed.'},
 {'q':'What is the effect of early communication with management?',
  'opts':['It lengthens the engagement',
          'It reduces late objections and improves accuracy',
          'It reduces independence',
          'No effect'],
  'a':1,
  'why':'Early communication clarifies scope and allows fact verification, reducing objections to wording and improving report accuracy.'},
]

sections = [
 {'h_ar':'١) الفكرة ببساطة','h_en':'1) The idea','ar':s1,'en':en_s1},
 {'h_ar':'٢) التفاصيل بند بند','h_en':'2) Detail by detail','ar':s2,'en':en_s2},
 {'h_ar':'٣) التطبيق المهني','h_en':'3) Professional application','ar':s3,'en':en_s3},
 {'h_ar':'٤) حالة عملية موسّعة','h_en':'4) Extended practice case','ar':s4,'en':en_s4},
 {'h_ar':'٥) نقاط للحفظ وأخطاء شائعة','h_en':'5) Memory points and common mistakes','ar':s5,'en':en_s5},
 {'h_ar':'٦) ملخص الفصل','h_en':'6) Chapter summary','ar':s6,'en':en_s6},
 {'h_ar':'٧) القواعد والمعادلات','h_en':'7) Rules and formulas','ar':s7,'en':en_s7},
]

d = {'slug':'c2-08','crumb_ar':'الجزء الثاني · القسم ج · الموضوع ٨','crumb_en':'Part 2 · Section C · Topic 8',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-08.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
