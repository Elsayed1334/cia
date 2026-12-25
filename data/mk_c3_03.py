# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'استراتيجية المراجعة الداخلية وعلاقات أصحاب المصلحة'
ar['sub'] = ('الجزء الثالث · القسم أ — الفرق بين الاستراتيجية والخطة السنوية، ومكوّنات استراتيجية الوظيفة، '
             'ورسم أصحاب المصلحة وفهم احتياجاتهم، وبناء علاقة عمل مع المجلس والإدارة تحمي الاستقلالية '
             'ولا تحوّل المراجع إلى مستشار تابع (المعايير 6.3 و9.1 و9.2 و11.1).')

ar['tree'] = [
 {'t': 'الاستراتيجية', 'kids': [
   'توجه طويل الأجل لا قائمة مهام',
   'فهم الحوكمة والمخاطر والرقابة',
   'قيمة الوظيفة ومزيج الخدمات',
   'نموذج التشغيل والقدرات']},
 {'t': 'أصحاب المصلحة', 'kids': [
   'المجلس ولجنة المراجعة',
   'الإدارة العليا ومالكو العمليات',
   'المراجع الخارجي والجهة التنظيمية',
   'الفريق نفسه']},
 {'t': 'العلاقة', 'kids': [
   'قناة تواصل محددة وإيقاع منتظم',
   'لقاءات خاصة مع لجنة المراجعة',
   'أخبار سيئة تُقال مبكرًا',
   'الاستقلالية لا العداء']},
 {'t': 'الخطر على العلاقة', 'kids': [
   'التحول إلى مستشار تابع',
   'إخفاء النتائج لإرضاء الإدارة',
   'تجاوز النطاق المعتمد',
   'علاقة شخصية تعيق الموضوعية']},
]

s1 = [
 {'type':'p','t':'الاستراتيجية ليست الخطة. الخطة تقول: أي مهمة في أي شهر. الاستراتيجية تقول: ما دور الوظيفة في المنشأة على مدى ثلاث إلى خمس سنوات، وأي قيمة تُقدّم، وبأي قدرات وأدوات، وبأي علاقة مع المجلس والإدارة. الوظيفة التي تعمل بلا استراتيجية تُنتج مهامًا صحيحة في اتجاه غير محدد.'},
 {'type':'p','t':'والعلاقة مع أصحاب المصلحة ليست ترفًا اجتماعيًا: هي شرط عملي للوصول إلى المعلومات وتنفيذ التوصيات. لكنها أيضًا أخطر ما يهدد الموضوعية: المراجع الذي يريد أن يكون محبوبًا يبدأ في تلطيف النتائج، والمراجع الذي يريد أن يكون مرهوبًا يفقد الوصول. المسار المهني بينهما: علاقة محترمة، صريحة، ومبنية على قاعدة مكتوبة.'},
 {'type':'note','t':'قاعدة: الاستراتيجية تحدد ما نفعله ولماذا، والخطة تحدد متى وبكم. والعلاقة الجيدة تُبنى على الصراحة لا على المجاملة.'},
]

s2 = [
 {'type':'h','t':'١) فهم بيئة المنشأة قبل رسم الاستراتيجية'},
 {'type':'p','t':'الاستراتيجية تبدأ بفهم الحوكمة وعمليات إدارة المخاطر والرقابة (المعيار 9.1): من يقرر، وكيف تُدار المخاطر، وأين توجد فجوات التأكيد. ويُبنى على ذلك سؤالان: أين تحتاج المنشأة إلى تأكيد لا يقدمه أحد؟ وأين نحن الأقدر على تقديمه؟'},
 {'type':'table','title':'مكوّنات استراتيجية الوظيفة',
  'head':['المكوّن','السؤال الذي يجيب عنه'],
  'rows':[
   ['الرسالة والقيمة','ما القيمة التي نضيفها للمنشأة؟'],
   ['مزيج الخدمات','تأكيد واستشارات بأي نسبة؟'],
   ['نموذج التشغيل','مركزي أم لا مركزي، داخلي أم مشاركة خارجية؟'],
   ['القدرات','أي مهارات وأدوات نحتاج خلال ثلاث سنوات؟'],
   ['التقنية والبيانات','أي وصول وأدوات تحليلات؟'],
   ['مؤشرات الأداء','كيف نعرف أننا ننجح؟'],
   ['مخاطر الوظيفة','ما الذي قد يعطّلنا؟']]},
 {'type':'h','t':'٢) مزيج الخدمات وخطر الاستشارات'},
 {'type':'p','t':'خدمات الاستشارات تضيف قيمة وتقرّب الوظيفة من الإدارة، لكنها تحمل خطرًا على الموضوعية إذا صمّم المراجع الضابط ثم راجعه. القاعدة: من صمّم أو نفّذ نظامًا لا يؤكد عليه لاحقًا؛ وإذا كان لا بد، فبإشراف مستقل وإفصاح واضح عن الإعاقة.'},
 {'type':'table','title':'التأكيد مقابل الاستشارة',
  'head':['الوجه','التأكيد','الاستشارة'],
  'rows':[
   ['المخرَج','استنتاج مستقل','مشورة وتوصية'],
   ['المسؤولية','المراجع','الإدارة'],
   ['خطر الموضوعية','منخفض','مرتفع إذا طال التصميم والتنفيذ'],
   ['الطلب','خطة معتمدة','طلب إدارة ضمن النطاق']]},
 {'type':'h','t':'٣) رسم أصحاب المصلحة'},
 {'type':'table','title':'من يحتاج ماذا',
  'head':['الطرف','ما يحتاجه','الإيقاع'],
  'rows':[
   ['لجنة المراجعة','تأكيد مستقل، مخاطر، قبول مخاطر، جودة الوظيفة','كل اجتماع + تقرير دوري'],
   ['الإدارة العليا','نتائج قابلة للتنفيذ ومخاطر الأعمال','دوري ووفق الحاجة'],
   ['مالكو العمليات','تواصل مبكر، دقة الوقائع، مساعدة في المعالجة','أثناء المهمة'],
   ['المراجع الخارجي','تنسيق وتقاسم نتائج','دوري'],
   ['الجهة التنظيمية','متطلبات وتقارير إلزامية','حسب اللوائح'],
   ['الفريق','تدريب وتطوير وعدالة تقييم','مستمر']]},
 {'type':'p','t':'العلاقة مع لجنة المراجعة لها خصوصية: خط إبلاغ وظيفي مباشر، ووصول دون عوائق إلى رئيس اللجنة، وجلسات خاصة بلا حضور الإدارة، وتقرير دوري عن الخطة والنتائج والموارد والجودة. هذه ليست بروتوكولات شكلية؛ هي ما يجعل الاستقلال فعليًا لا نظريًا.'},
 {'type':'h','t':'٤) إدارة العلاقة بلا مساس بالموضوعية'},
 {'type':'ul','items':[
   'أخبر بالنتائج الجوهرية مبكرًا، لا في التقرير النهائي.',
   'افصل بين العلاقة الشخصية والقرار المهني الموثق.',
   'لا تعد بنتيجة قبل استكمال الدليل.',
   'لا تتنازل عن ذكر نتيجة جوهرية مقابل تعاون مستقبلي.',
   'أفصح عن أي إعاقة موضوعية وتنحَّ عن المهمة عند اللزوم.',
   'احتفظ بحق الوصول الكامل مكتوبًا في الميثاق.']},
]

s3 = [
 {'type':'p','t':'الأسئلة تُعطى كمواقف علاقة أو كطلب استراتيجي. المفتاح: هل هذا الطلب داخل النطاق المعتمد؟ وهل يمس الموضوعية أو الاستقلالية؟ وهل يغيّر مزيج الخدمات دون موافقة المجلس؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['المدير التنفيذي يطلب «مراجعة سريعة» بلا توثيق','رفض: كل مهمة موثقة ومخططة أو معتمدة كطلب خاص'],
   ['الإدارة تطلب من المراجع تصميم ضوابط ثم مراجعتها','قبول التصميم مع إفصاح، ورفض التأكيد اللاحق أو بإشراف مستقل'],
   ['لجنة المراجعة تطلب تقريرًا عن الجودة والموارد','التزام استراتيجي: تقرير دوري عن الأداء والجودة والموارد'],
   ['رئيس اللجنة يطلب جلسة خاصة','حق أصيل: تُعقد بلا حضور الإدارة وتُوثّق مخرجاتها'],
   ['طلب توسيع الاستشارات إلى ٤٠٪ من الساعات','يُعرض على المجلس لتعديل الاستراتيجية، لا يُقرَّر من الإدارة'],
   ['علاقة ودية مع مالك عملية يطلب تلطيف نتيجة','الرفض مع شرح الأثر، وتوثيق الطلب']]},
 {'type':'p','t':'في أسئلة «من يعتمد الاستراتيجية؟» الجواب: المجلس (لجنة المراجعة) بالتشاور مع الإدارة العليا. وفي أسئلة «من يعتمد الخطة السنوية؟» الجواب أيضًا المجلس. أما الإدارة فتُستشار، ولا تعتمد.'},
]

s4 = [
 {'type':'p','t':'وظيفة مراجعة داخلية في مجموعة خدمات، استراتيجيتها الحالية ثلاث سنوات قديمة: ٨٥٪ من الساعات تأكيد يدوي على الفروع، والاستشارات ٥٪، ولا وصول مباشر إلى بيانات النظام المالي. لجنة المراجعة تشكو من أن التقارير «متأخرة وقليلة الأثر».'},
 {'type':'table','title':'خيارات تحديث الاستراتيجية',
  'head':['الخيار','الأثر','الحكم'],
  'rows':[
   ['الاستمرار كما هو','تغطية فروع لا مخاطر','مرفوض'],
   ['التحول إلى استشارات بشكل كبير','قيمة سريعة لكن موضوعية معرضة للخطر','مرفوض بلا ضوابط'],
   ['تحليلات ووصول للبيانات + مزيج متوازن','تغطية أوسع وقيمة أعلى','الأنسب'],
   ['زيادة الفريق بلا أدوات','ساعات أكثر بالطريقة نفسها','محدود الأثر']]},
 {'type':'calc','title':'تكلفة بناء القدرات والعائد',
  'lines':[
   ['أداة تحليلات وتراخيص (٣ سنوات)','١٨٠٬٠٠٠ ريال'],
   ['تدريب الفريق على التحليلات','١٢٠٬٠٠٠ ريال'],
   ['مشاركة خارجية لسد الفجوة في السنة الأولى','٢٥٠٬٠٠٠ ريال'],
   ['إجمالي الاستثمار','٥٥٠٬٠٠٠ ريال'],
   ['ساعات يدوية تُوفَّر سنويًا','٩٠٠ ساعة'],
   ['تكلفة الساعة الداخلية','١٨٠ ريال'],
   ['التوفير السنوي','١٦٢٬٠٠٠ ريال'],
   ['فترة الاسترداد','٣٫٤ سنة'],
   ['مؤشر إضافي','رفع نسبة التغطية من ٤٥٪ إلى ٧٠٪ من المخاطر العالية']]},
 {'type':'note','t':'الاسترداد وحده لا يكفي كمبرر: القيمة الحقيقية في التغطية. لكن الرقم يجعل الحجة قابلة للاعتماد أمام لجنة المراجعة، ويحوّل «نحتاج أدوات» إلى خطة قابلة للموافقة.'},
]

s5 = [
 {'type':'ul','items':[
   'الاستراتيجية توجه طويل الأجل، والخطة مهام سنة.',
   'الاستراتيجية تعتمدها لجنة المراجعة بالتشاور مع الإدارة العليا.',
   'رسم أصحاب المصلحة يحدد من يحتاج ماذا وبأي إيقاع.',
   'خط إبلاغ وظيفي مباشر إلى لجنة المراجعة شرط استقلال.',
   'الجلسات الخاصة حق أصيل للجنة.',
   'الاستشارات المفيدة قد تمس الموضوعية إذا طال التصميم.',
   'العلاقة الجيدة تُبنى على الصراحة لا المجاملة.',
   'النتائج الجوهرية تُقال مبكرًا لا في التقرير.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار الاستراتيجية شعارات؛ ترك الإدارة تعتمد مزيج الخدمات؛ إخفاء نتيجة لإرضاء مالك عملية؛ تصميم ضابط ثم تأكيده؛ وإهمال تقرير الجودة والموارد للجنة.'},
]

s6 = [
 {'type':'p','t':'الاستراتيجية تحدد دور الوظيفة وقيمتها وقدراتها وعلاقاتها، والخطة تُترجمها إلى مهام. وعلاقات أصحاب المصلحة تُدار بإيقاع محدد وصراحة مبكرة، مع حماية الاستقلالية عبر الميثاق وخط الإبلاغ والجلسات الخاصة. العلاقة القوية تُسهّل الوصول والتنفيذ، لكنها لا تُشترى بتنازل مهني.'},
 {'type':'ul','items':[
   'الاستراتيجية قبل الخطة.',
   'المجلس يعتمد، والإدارة تُستشار.',
   'كل صاحب مصلحة له احتياج وإيقاع.',
   'الصراحة المبكرة تحمي العلاقة أكثر من التأجيل.',
   'الاستقلالية تُحمى بالميثاق لا بالشخصية.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['من يعتمد الاستراتيجية والخطة؟','لجنة المراجعة/المجلس'],
   ['ما الفرق بين الاستراتيجية والخطة؟','توجه ٣–٥ سنوات مقابل مهام سنة'],
   ['ما شرط الاستقلال الفعلي؟','خط إبلاغ وظيفي مباشر ووصول كامل وميثاق'],
   ['متى تُعقد جلسة خاصة؟','بطلب اللجنة أو عند الحاجة لبحث بلا حضور الإدارة'],
   ['متى تُرفض الاستشارة؟','عند تصميم وتنفيذ نظام سنؤكد عليه لاحقًا'],
   ['ما الذي يُبلَّغ دوريًا للجنة؟','الخطة والنتائج والموارد والجودة وقبول المخاطر'],
   ['متى تُعدّل الاستراتيجية؟','عند تغيّر المخاطر أو التوقعات أو القدرات، باعتماد المجلس']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['نسبة مزيج الخدمات','ساعات الاستشارات ÷ إجمالي الساعات'],
   ['فترة الاسترداد','إجمالي الاستثمار ÷ التوفير السنوي'],
   ['التوفير السنوي','ساعات موفرة × تكلفة الساعة'],
   ['نسبة التغطية','المخاطر المغطاة ÷ المخاطر العالية المسجلة']]},
]

en = {}
en['title'] = 'Internal audit strategy and stakeholder relationships'
en['sub'] = ('Part 3 · Section A — strategy versus the annual plan, the components of a function strategy, '
             'mapping stakeholders and their needs, and building a working relationship with the board and '
             'management that protects independence without turning the auditor into a dependent consultant '
             '(Standards 6.3, 9.1, 9.2 and 11.1).')

en['tree'] = [
 {'t': 'Strategy', 'kids': [
   'A long-term direction, not a task list',
   'Understanding governance, risk and control',
   'The function’s value and service mix',
   'Operating model and capabilities']},
 {'t': 'Stakeholders', 'kids': [
   'The board and audit committee',
   'Senior management and process owners',
   'External auditor and regulator',
   'The team itself']},
 {'t': 'The relationship', 'kids': [
   'A defined channel and a regular rhythm',
   'Private sessions with the audit committee',
   'Bad news delivered early',
   'Independence, not hostility']},
 {'t': 'Risks to the relationship', 'kids': [
   'Becoming a dependent consultant',
   'Suppressing results to please management',
   'Working outside the approved scope',
   'Personal ties impairing objectivity']},
]

en_s1 = [
 {'type':'p','t':'Strategy is not the plan. The plan says which engagement in which month. The strategy says what the function’s role is over three to five years, what value it delivers, with which capabilities and tools, and in what relationship with the board and management. A function without a strategy produces correct engagements in an undefined direction.'},
 {'type':'p','t':'Stakeholder relationships are not social decoration: they are a practical condition for access to information and for recommendations being implemented. They are also the most common threat to objectivity: an auditor who wants to be liked starts softening findings, and an auditor who wants to be feared loses access. The professional path between them is a respectful, candid relationship built on a written mandate.'},
 {'type':'note','t':'Rule: strategy sets what we do and why, the plan sets when and how much. A good relationship is built on candour, not on flattery.'},
]

en_s2 = [
 {'type':'h','t':'1) Understanding the organization before writing strategy'},
 {'type':'p','t':'Strategy starts with understanding governance, risk management and control processes (Standard 9.1): who decides, how risk is managed, and where assurance gaps sit. Two questions follow: where does the organization need assurance that nobody provides, and where are we best placed to provide it?'},
 {'type':'table','title':'Components of a function strategy',
  'head':['Component','The question it answers'],
  'rows':[
   ['Mission and value','What value do we add to the organization?'],
   ['Service mix','Assurance and advisory, in what proportion?'],
   ['Operating model','Centralized or decentralized, in-house or co-sourced?'],
   ['Capabilities','Which skills and tools do we need over three years?'],
   ['Technology and data','What access and analytics tools?'],
   ['Performance measures','How do we know we are succeeding?'],
   ['Risks to the function','What could disable us?']]},
 {'type':'h','t':'2) Service mix and the advisory risk'},
 {'type':'p','t':'Advisory services add value and bring the function closer to management, but they carry an objectivity risk if the auditor designs a control and later audits it. The rule: whoever designed or implemented a system does not later provide assurance on it; where unavoidable, do it under independent supervision with the impairment clearly disclosed.'},
 {'type':'table','title':'Assurance versus advisory',
  'head':['Aspect','Assurance','Advisory'],
  'rows':[
   ['Output','An independent conclusion','Advice and recommendation'],
   ['Responsibility','The auditor','Management'],
   ['Objectivity risk','Low','High if design and implementation extend'],
   ['Demand','Approved plan','Management request within scope']]},
 {'type':'h','t':'3) Mapping stakeholders'},
 {'type':'table','title':'Who needs what',
  'head':['Party','What they need','Rhythm'],
  'rows':[
   ['Audit committee','Independent assurance, risks, risk acceptance, function quality','Each meeting plus periodic reporting'],
   ['Senior management','Actionable results and business risk','Periodic and on demand'],
   ['Process owners','Early contact, factual accuracy, help with remediation','During the engagement'],
   ['External auditor','Coordination and shared results','Periodic'],
   ['Regulator','Requirements and mandatory reports','As required by rules'],
   ['The team','Training, development and fair evaluation','Continuous']]},
 {'type':'p','t':'The audit committee relationship is special: a direct functional reporting line, unimpeded access to the committee chair, private sessions without management present, and periodic reporting on plan, results, resources and quality. These are not ceremonial protocols; they are what makes independence real rather than theoretical.'},
 {'type':'h','t':'4) Managing the relationship without damaging objectivity'},
 {'type':'ul','items':[
   'Share significant findings early, not at the final report.',
   'Separate the personal relationship from the documented professional decision.',
   'Never promise a conclusion before the evidence is complete.',
   'Never trade a significant finding for future cooperation.',
   'Disclose any impairment to objectivity and step aside when required.',
   'Keep full access rights written into the charter.']},
]

en_s3 = [
 {'type':'p','t':'Questions arrive as relationship situations or as a strategic request. The key: is this inside the approved scope, does it impair objectivity or independence, and does it change the service mix without board approval?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['The CEO asks for a “quick review” with no documentation','Refuse: every engagement is planned and documented, or approved as a special request'],
   ['Management asks the auditor to design controls and then audit them','Accept the design with disclosure, decline the later assurance or provide it under independent supervision'],
   ['The audit committee asks for a report on quality and resources','A strategic commitment: periodic reporting on performance, quality and resources'],
   ['The committee chair asks for a private session','An inherent right: held without management and its outcomes documented'],
   ['A request to expand advisory to 40% of hours','Present it to the board to amend the strategy; management does not decide it'],
   ['A friendly process owner asks to soften a finding','Refuse, explain the effect, and document the request']]},
 {'type':'p','t':'On who approves the strategy, the answer is the board (audit committee) in consultation with senior management. On who approves the annual plan, also the board. Management is consulted; it does not approve.'},
]

en_s4 = [
 {'type':'p','t':'An internal audit function at a services group has a three-year-old strategy: 85% of hours on manual branch assurance, 5% advisory, and no direct access to financial system data. The audit committee complains that reports are late and low-impact.'},
 {'type':'table','title':'Options for refreshing the strategy',
  'head':['Option','Effect','Verdict'],
  'rows':[
   ['Continue as is','Branch coverage rather than risk coverage','Rejected'],
   ['Shift heavily into advisory','Fast value but objectivity at risk','Rejected without controls'],
   ['Analytics, data access and a balanced mix','Wider coverage and higher value','Best'],
   ['More staff with no tools','More hours the same way','Limited effect']]},
 {'type':'calc','title':'Capability cost and return',
  'lines':[
   ['Analytics tool and licences (3 years)','SAR 180,000'],
   ['Team analytics training','SAR 120,000'],
   ['External co-sourcing for the first-year gap','SAR 250,000'],
   ['Total investment','SAR 550,000'],
   ['Manual hours saved per year','900 hours'],
   ['Internal cost per hour','SAR 180'],
   ['Annual saving','SAR 162,000'],
   ['Payback period','3.4 years'],
   ['Additional measure','High-risk coverage rises from 45% to 70%']]},
 {'type':'note','t':'Payback alone is not the justification; the real value is coverage. But the number makes the case approvable before the audit committee and turns “we need tools” into a plan that can be agreed.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Strategy sets the long-term direction; the plan sets a year of engagements.',
   'The audit committee approves the strategy in consultation with senior management.',
   'Stakeholder mapping defines who needs what, at what rhythm.',
   'A direct functional reporting line to the audit committee is a condition of independence.',
   'Private sessions with the committee are an inherent right.',
   'Useful advisory work can impair objectivity when design extends too far.',
   'A good relationship rests on candour, not flattery.',
   'Significant findings are shared early, not in the final report.']},
 {'type':'note','t':'Common mistakes: treating strategy as slogans; letting management approve the service mix; suppressing a finding to please a process owner; designing a control then auditing it; and neglecting quality and resource reporting to the committee.'},
]

en_s6 = [
 {'type':'p','t':'Strategy defines the function’s role, value, capabilities and relationships, and the plan translates it into engagements. Stakeholder relationships run on a defined rhythm and early candour, with independence protected by the charter, the reporting line and private sessions. A strong relationship eases access and implementation, but it is never bought with a professional concession.'},
 {'type':'ul','items':[
   'Strategy before plan.',
   'The board approves; management is consulted.',
   'Every stakeholder has a need and a rhythm.',
   'Early candour protects the relationship better than delay.',
   'Independence is protected by the charter, not by personality.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Who approves strategy and plan?','The board or audit committee'],
   ['What separates strategy from plan?','A 3–5 year direction versus one year of engagements'],
   ['What makes independence real?','A direct functional reporting line, full access and a charter'],
   ['When is a private session held?','At the committee’s request or when a matter needs discussion without management'],
   ['When is advisory work refused?','When it means designing and implementing a system we will later assure'],
   ['What is reported periodically to the committee?','Plan, results, resources, quality and risk acceptance'],
   ['When is the strategy revised?','When risks, expectations or capabilities change, approved by the board']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Advisory share','Advisory hours ÷ total hours'],
   ['Payback period','Total investment ÷ annual saving'],
   ['Annual saving','Hours saved × cost per hour'],
   ['Coverage ratio','Risks covered ÷ high risks on the register']]},
]

mcq_ar = [
 {'q':'ما الفرق بين الاستراتيجية والخطة السنوية؟',
  'opts':['لا فرق','الاستراتيجية توجه طويل الأجل والخطة مهام سنة','الخطة أطول','الاستراتيجية يعتمدها المدير المالي'],
  'a':1,
  'why':'الاستراتيجية تحدد الدور والقيمة والقدرات والعلاقات، والخطة تُترجمها إلى مهام وساعات.'},
 {'q':'من يعتمد استراتيجية المراجعة الداخلية؟',
  'opts':['المدير التنفيذي','لجنة المراجعة/المجلس بالتشاور مع الإدارة العليا','مدير المخاطر','المدير المالي'],
  'a':1,
  'why':'الاستراتيجية والخطة من صلاحية المجلس؛ الإدارة تُستشار ولا تعتمد.'},
 {'q':'ما الذي يحمي الاستقلال فعليًا؟',
  'opts':['شخصية قوية للمراجع','خط إبلاغ وظيفي مباشر وميثاق ووصول كامل','علاقة جيدة مع الإدارة','تقرير سنوي'],
  'a':1,
  'why':'الاستقلال مؤسسي: خط إبلاغ، وميثاق، ووصول غير مقيد، وجلسات خاصة مع اللجنة.'},
 {'q':'طلب المدير التنفيذي «مراجعة سريعة بلا توثيق». القرار؟',
  'opts':['قبول لتسريع العمل','رفض: كل مهمة موثقة أو معتمدة كطلب خاص','تنفيذ شفهي','تأجيل الطلب'],
  'a':1,
  'why':'التوثيق شرط مهني؛ المهمة غير الموثقة لا يمكن الدفاع عنها ولا تُشرح للجنة.'},
 {'q':'ما خطر الاستشارات على الموضوعية؟',
  'opts':['لا خطر','تصميم نظام ثم تأكيده لاحقًا','ارتفاع التكلفة','طول المهام'],
  'a':1,
  'why':'من صمّم أو نفّذ لا يؤكد باستقلال؛ وهذا سبب وجوب الفصل أو الإفصاح.'},
 {'q':'جلسة خاصة مع لجنة المراجعة بلا حضور الإدارة:',
  'opts':['ممنوعة','حق أصيل للجنة وتُوثّق مخرجاتها','تحتاج موافقة المدير المالي','تُعقد مرة واحدة فقط'],
  'a':1,
  'why':'الجلسة الخاصة وسيلة تأكيد مباشرة للجنة، وتُوثّق مخرجاتها دون كشف ما لا يجوز.'},
 {'q':'طلب توسيع الاستشارات إلى ٤٠٪ من الساعات يُقرَّر بـ:',
  'opts':['موافقة الإدارة','اعتماد المجلس لتعديل الاستراتيجية','قرار CAE وحده','طلب مالك العملية'],
  'a':1,
  'why':'مزيج الخدمات جزء من الاستراتيجية، وتغييره يحتاج اعتماد المجلس.'},
 {'q':'ما أفضل توقيت لإبلاغ مالك العملية بنتيجة جوهرية؟',
  'opts':['في التقرير النهائي','مبكرًا قبل التقرير للتحقق من الوقائع','بعد اجتماع اللجنة','لا يُبلّغ'],
  'a':1,
  'why':'الإبلاغ المبكر يصحح الوقائع ويقلل الاعتراض ويمنع مفاجأة الإدارة واللجنة.'},
]

en_mcq = [
 {'q':'What separates strategy from the annual plan?',
  'opts':['Nothing','Strategy is a long-term direction; the plan is one year of engagements','The plan is longer','The CFO approves strategy'],
  'a':1,
  'why':'Strategy sets role, value, capabilities and relationships; the plan translates it into engagements and hours.'},
 {'q':'Who approves internal audit strategy?',
  'opts':['The CEO','The board or audit committee in consultation with senior management','The risk director','The CFO'],
  'a':1,
  'why':'Strategy and plan are board responsibilities; management is consulted and does not approve.'},
 {'q':'What makes independence real?',
  'opts':['A strong auditor personality','A direct functional reporting line, a charter and full access','A good relationship with management','An annual report'],
  'a':1,
  'why':'Independence is structural: a reporting line, a charter, unrestricted access and private sessions with the committee.'},
 {'q':'The CEO asks for a “quick undocumented review”. The decision?',
  'opts':['Accept to move faster','Refuse: every engagement is documented or approved as a special request','Do it orally','Defer the request'],
  'a':1,
  'why':'Documentation is a professional requirement; an undocumented engagement cannot be defended or explained to the committee.'},
 {'q':'What is the objectivity risk in advisory work?',
  'opts':['None','Designing a system and later assuring it','Higher cost','Longer engagements'],
  'a':1,
  'why':'Whoever designed or implemented cannot independently assure; hence separation or disclosure.'},
 {'q':'A private session with the audit committee without management:',
  'opts':['Is prohibited','Is an inherent committee right, with outcomes documented','Needs CFO approval','Happens once only'],
  'a':1,
  'why':'A private session is a direct assurance channel for the committee, with outcomes documented appropriately.'},
 {'q':'A request to raise advisory to 40% of hours is decided by:',
  'opts':['Management approval','Board approval amending the strategy','The CAE alone','The process owner'],
  'a':1,
  'why':'Service mix is part of strategy and changing it requires board approval.'},
 {'q':'What is the best timing to tell a process owner about a significant finding?',
  'opts':['In the final report','Early, before the report, to verify the facts','After the committee meeting','Never'],
  'a':1,
  'why':'Early communication corrects facts, reduces objections and avoids surprising management and the committee.'},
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

ar['mcq'] = mcq_ar
en['mcq'] = en_mcq

d = {'slug':'c3-03','crumb_ar':'الجزء الثالث · القسم أ · الموضوع ٣','crumb_en':'Part 3 · Section A · Topic 3',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-03.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
