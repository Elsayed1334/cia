# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إدارة عمليات المراجعة الداخلية ومقدمو الخدمة الخارجيون'
ar['sub'] = ('الجزء الثالث · القسم أ — كيف تُدار وظيفة المراجعة الداخلية يومًا بيوم: منهجية موثقة، '
             'وجدارة بالموارد، وتنسيق مع مقدمي التأكيد الآخرين، والاستعانة بمقدم خدمة خارجي دون أن تنتقل '
             'المسؤولية عن الجودة والاستقلالية (المعايير 9.3 و9.5 و10.1–10.3).')

ar['tree'] = [
 {'t': 'المنهجية', 'kids': [
   'دليل مراجعة مكتوب وقوالب',
   'سير عمل موحد من التخطيط للتقرير',
   'أدوات التحليلات وأدوات أوراق العمل',
   'المنهجية تجعل الجودة قابلة للتكرار']},
 {'t': 'الموارد', 'kids': [
   'ميزانية الساعات وتوزيعها',
   'نسبة الوقت الإداري والتدريبي',
   'جدول المهام والتغطية',
   'مخاطر فقدان شخص مفتاحي']},
 {'t': 'المقدم الخارجي', 'kids': [
   'الاستعانة الكاملة والمشاركة الجزئية',
   'خبير موضوعي لمهارة غير متوفرة',
   'العناية الواجبة قبل الاختيار',
   'الإشراف على المزود ومراجعة مخرجاته']},
 {'t': 'التنسيق والاعتماد', 'kids': [
   'المراجع الخارجي والجهة التنظيمية',
   'خطوط الدفاع الثانية',
   'تقليل ازدواج العمل',
   'شروط الاعتماد على عمل الآخرين']},
]

s1 = [
 {'type':'p','t':'إدارة الوظيفة ليست إدارة مهام متفرقة، بل إدارة مشروع دائم له منهجية وموارد وتعاقدات وعلاقات. المدير التنفيذي للمراجعة الداخلية (CAE) مسؤول عن أن يعمل الفريق بالطريقة نفسها في كل مهمة، وأن تكون الموارد كافية لما وعد به في الخطة، وأن يكون كل طرف خارجي يعمل معه تحت إشرافه لا بدلًا عنه.'},
 {'type':'p','t':'السؤال الذي يتكرر في الاختبار: «من المسؤول؟». عند الاستعانة بمقدم خدمة خارجي أو خبير، قد تنتقل بعض التنفيذ، لكن المسؤولية عن الاستقلالية والموضوعية والجودة والالتزام بالمعايير تبقى على CAE والمجلس. المزود أداة، لا بديل عن المسؤولية.'},
 {'type':'note','t':'قاعدة: المنهجية تمنع الاختلاف بين المراجعين، والميزانية تمنع الوعود التي لا تُنفّذ، والإشراف على المزود يمنع شراء «تأكيد جاهز» بلا أساس.'},
]

s2 = [
 {'type':'h','t':'١) المنهجية المكتوبة'},
 {'type':'p','t':'المنهجية هي الطريقة المعتمدة لأداء العمل: دليل المراجعة، القوالب (خطة مهمة، برنامج، ورقة عمل، تقرير)، سير العمل والموافقات، أدوات التحليل، وقواعد الجودة والتوثيق. الوظيفة التي تعتمد على اجتهاد كل مراجع تُنتج جودة متفاوتة، وأول ما يُسأل عنه CAE عند تقييم الجودة الخارجي هو: هل المنهجية موثقة ومطبقة فعليًا؟'},
 {'type':'table','title':'مكوّنات المنهجية وأثرها',
  'head':['المكوّن','ماذا يضبط','الخطر إذا غاب'],
  'rows':[
   ['دليل المراجعة','المصطلحات والخطوات والمسؤوليات','اختلاف الأساليب وتفاوت الجودة'],
   ['القوالب','شكل المخرجات وحدودها الدنيا','أوراق عمل ناقصة وتقارير غير متسقة'],
   ['سير العمل والموافقات','من يعتمد ماذا ومتى','تخطٍّ للإشراف وضعف المساءلة'],
   ['أدوات التحليلات','استخراج البيانات وتحليلها','اعتماد على العينات اليدوية وحدها'],
   ['قواعد التوثيق','ما يُحفظ وكيف يُحفظ','نتائج بلا دليل وضياع ذاكرة الوظيفة']]},
 {'type':'h','t':'٢) إدارة الموارد والوقت'},
 {'type':'p','t':'الميزانية السنوية تُبنى على ساعات متاحة لا على ساعات نظرية: تُخصم الإجازات والوقت الإداري والتدريب والاجتماعات، ثم تُقارن الساعات المتاحة بساعات الخطة. الفجوة تُحل بثلاثة طرق فقط: تقليص النطاق، أو الاستعانة بمصادر خارجية، أو طلب موارد إضافية من المجلس. وأي وعد بتغطية تفوق الساعات المتاحة هو وعد سيُخلَف.'},
 {'type':'table','title':'بنود الميزانية النموذجية',
  'head':['البند','النسبة التقريبية','ملاحظة'],
  'rows':[
   ['مهام المراجعة المخططة','٧٠–٧٥٪','التغطية الفعلية للمخاطر'],
   ['مهام غير مخططة واستشارات','١٠–١٥٪','طلبات الإدارة والمهام الطارئة'],
   ['إدارة وإشراف وتدريب','١٠–١٥٪','جودة العمل وبناء القدرات'],
   ['متابعة التوصيات','٣–٥٪','إغلاق الحلقة']]},
 {'type':'h','t':'٣) مقدم الخدمة الخارجي: الأنواع والمتى'},
 {'type':'ul','items':[
   'استعانة كاملة: وظيفة كاملة يُديرها مزود خارجي (شائع في المنشآت الصغيرة).',
   'مشاركة جزئية: مزود ينفّذ مهامًا محددة تحت إشراف الوظيفة الداخلية.',
   'خبير موضوعي: مهارة غير متوفرة داخليًا (أمن معلومات، تقييم، ضريبة، هندسة).',
   'مزود أدوات أو تحليلات: تقنية لا تُنقل المسؤولية معها.',
   'مزود تصديق أو تقييم جودة خارجي: دور مختلف عن تنفيذ المهام.']},
 {'type':'p','t':'الدافع للاستعانة الخارجية ثلاثة: نقص الكفاءة التخصصية، نقص الساعات، أو متطلب تنظيمي. والدافع الخاطئ: تجنّب مسؤولية أو الحصول على رأي جاهز يدعم موقفًا مسبقًا.'},
 {'type':'h','t':'٤) العناية الواجبة والإشراف على المزود'},
 {'type':'table','title':'ما يُفحص قبل التعاقد وما يُتابع بعده',
  'head':['قبل التعاقد','بعد التعاقد'],
  'rows':[
   ['الكفاءة والاعتماد المهني','مطابقة المنهجية المتفق عليها'],
   ['الاستقلالية وتعارض المصالح','إشراف CAE على الفريق الخارجي'],
   ['السمعة والأعمال المشابهة','مراجعة أوراق العمل والمخرجات'],
   ['السرية وحماية البيانات','الوصول إلى أوراق العمل وملكيتها'],
   ['التأمين المهني والسعر','تقييم الجودة والتغذية الراجعة']]},
 {'type':'p','t':'المسؤولية لا تُفوَّض: المزود يعمل ضمن نطاق محدد ومنهجية معتمدة، وCAE يراجع مخرجاته قبل التقرير ويحتفظ بأوراق العمل. عقد بلا شرط وصول إلى أوراق العمل عيب جوهري، لأنه يمنع الإشراف ويمنع الدفاع عن النتيجة لاحقًا.'},
 {'type':'h','t':'٥) التنسيق والاعتماد على عمل الآخرين'},
 {'type':'p','t':'وظيفة المراجعة ليست الجهة الوحيدة التي تُنتج تأكيدًا: هناك المراجع الخارجي، وإدارة المخاطر، والامتثال، والرقابة الداخلية، والجهة التنظيمية، وتقييم الجودة. التنسيق يقلل ازدواج الاختبار، ويوسّع التغطية، ويمنع تناقض الرسائل إلى المجلس. الاعتماد على عمل طرف آخر ممكن بشروط: تقييم كفاءته وموضوعيته، وملاءمة نطاقه، وتوثيق أساس الاعتماد.'},
 {'type':'table','title':'الطرف وماذا يُنسّق معه',
  'head':['الطرف','محور التنسيق'],
  'rows':[
   ['المراجع الخارجي','الاعتماد المتبادل، تقاسم النتائج، تجنب ازدواج العمل'],
   ['إدارة المخاطر','سجل المخاطر وأولويات الخطة'],
   ['الامتثال','نتائج الاختبارات ومؤشرات المخالفات'],
   ['الرقابة الداخلية','تصميم الضوابط ونتائج اختبارها'],
   ['الجهة التنظيمية','المتطلبات والتقارير الإلزامية']]},
]

s3 = [
 {'type':'p','t':'الأسئلة هنا تُعطى كمواقف إدارية، والمطلوب عادة «ما القرار الصحيح؟». المفتاح ثلاثة أسئلة: هل هذا العمل من صميم مسؤولية CAE؟ هل الاستعانة الخارجية تعالج نقصًا حقيقيًا؟ وهل بقي الإشراف والتوثيق بيد الوظيفة؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['المدير المالي يرشّح مزودًا ينفّذ المهمة بمنهجيته الخاصة','قبول بعد عناية واجبة، بشرط الالتزام بالمنهجية المعتمدة وإشراف CAE'],
   ['المزود يرفض إتاحة أوراق العمل','رفض التعاقد: يمنع الإشراف والدفاع عن النتيجة'],
   ['طلب تغطية تفوق الساعات المتاحة','إبلاغ المجلس بالخيارات: تقليص النطاق أو موارد إضافية'],
   ['المراجع الخارجي يطلب نتائج اختبارات داخلية','مشاركة ممكنة ضمن حدود السرية والاستقلالية وبموافقة المجلس'],
   ['خبير أمن معلومات لمهمة تقنية','استعانة مشروعة: مهارة غير متوفرة، مع إشراف داخلي'],
   ['مزود خارجي يعد بتقرير «يفيد» نتيجة معينة','تعارض مصالح ظاهر: يُرفض ويُوثّق']]},
 {'type':'p','t':'في الأسئلة التي تسأل «من المسؤول عن الجودة عند الاستعانة بمقدم خارجي؟» الجواب دائمًا CAE. وفي التي تسأل «ما أول خطوة قبل التعاقد؟» الجواب العناية الواجبة: كفاءة واستقلالية وسرية، لا السعر أولًا.'},
]

s4 = [
 {'type':'p','t':'وظيفة مراجعة داخلية في شركة توزيع: ثلاثة مراجعين، ميزانية ٢٤٠٠ ساعة سنوية، وخطة معتمدة بـ٢١٠٠ ساعة. في الربع الثاني طلب المجلس مهمة أمن معلومات، ولا يوجد في الفريق مؤهل تقني.'},
 {'type':'table','title':'الخيارات أمام CAE',
  'head':['الخيار','الأثر','الحكم'],
  'rows':[
   ['تنفيذ داخلي بلا كفاءة','تقرير ضعيف وخطر سمعة','مرفوض'],
   ['تأجيل مهمة أخرى','تغطية أقل لمخاطر معتمدة','مقبول بموافقة المجلس'],
   ['مشاركة جزئية مع خبير','كفاءة + إشراف داخلي','الأفضل'],
   ['تكليف مزود كامل بلا إشراف','فقدان المسؤولية والتوثيق','مرفوض']]},
 {'type':'calc','title':'حساب الساعات وتكلفة التغطية',
  'lines':[
   ['إجمالي ساعات الوظيفة السنوية','٢٬٤٠٠'],
   ['إداري وتدريب وإجازات (٢٣٪)','٥٥٢'],
   ['ساعات متاحة للمهام','١٬٨٤٨'],
   ['ساعات الخطة المعتمدة','٢٬١٠٠'],
   ['العجز','٢٥٢ ساعة'],
   ['مهمة أمن المعلومات المطلوبة','٢٢٠ ساعة'],
   ['تغطية العجز بمشاركة خارجية (٤٥٠ ريال/ساعة)','٩٩٬٠٠٠ ريال'],
   ['تكلفة الساعة الداخلية','١٨٠ ريال'],
   ['القرار','مشاركة خارجية لمهمة أمن المعلومات مع إشراف داخلي، وإبلاغ المجلس بالعجز المتبقي ٣٢ ساعة']]},
 {'type':'note','t':'الرقم الذي يحسم القرار ليس السعر وحده، بل الساعات المتاحة فعليًا. الوظيفة التي تعد بتغطية ٢١٠٠ ساعة من ١٨٤٨ ساعة متاحة تُنتج تقارير متأخرة أو ناقصة، وكلاهما أسوأ من إبلاغ المجلس بالحقيقة مسبقًا.'},
]

s5 = [
 {'type':'ul','items':[
   'CAE مسؤول عن الجودة والاستقلالية حتى مع مقدم خارجي.',
   'الاستعانة الخارجية لثلاثة أسباب: كفاءة، ساعات، متطلب تنظيمي.',
   'قبل التعاقد: عناية واجبة (كفاءة، استقلالية، سرية).',
   'بعد التعاقد: إشراف، مراجعة مخرجات، وصول إلى أوراق العمل.',
   'المنهجية المكتوبة شرط جودة قابلة للتكرار.',
   'الميزانية تُبنى على ساعات متاحة لا على ساعات نظرية.',
   'التنسيق مع الآخرين يقلل الازدواج ويوحّد الرسائل.',
   'الاعتماد على عمل طرف آخر يحتاج تقييمًا وتوثيقًا.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار العقد الخارجي نقلًا للمسؤولية؛ اختيار المزود بالسعر فقط؛ عدم الاحتفاظ بأوراق عمل المزود؛ الاعتماد على عمل المراجع الخارجي بلا تقييم؛ ووعد المجلس بتغطية تفوق الموارد المتاحة.'},
]

s6 = [
 {'type':'p','t':'إدارة العمليات تعني منهجية موثقة، وموارد محسوبة، وتعاقدات مشرفة عليها، وتنسيقًا مع بقية جهات التأكيد. المقدم الخارجي يضيف كفاءة أو ساعات، لكنه لا يضيف استقلالية ولا ينقل مسؤولية: CAE يبقى المسؤول أمام المجلس عن الجودة والتوثيق والالتزام بالمعايير.'},
 {'type':'ul','items':[
   'المنهجية تضبط الجودة قبل أن تُقاس.',
   'الميزانية الصادقة تحمي المصداقية.',
   'المزود تحت الإشراف لا بدلًا عنه.',
   'التنسيق يوسّع التغطية بلا ازدواج.',
   'التوثيق هو ما يمكن الدفاع به لاحقًا.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['من المسؤول عند الاستعانة بمزود؟','CAE، والمسؤولية لا تُفوَّض'],
   ['ما أول خطوة قبل التعاقد؟','عناية واجبة: كفاءة واستقلالية وسرية'],
   ['ما شرط قبول منهجية المزود؟','مطابقتها للمعايير المعتمدة وإشراف داخلي'],
   ['كيف تُبنى الميزانية؟','ساعات متاحة = إجمالي − إداري وتدريب وإجازات'],
   ['كيف تُعالج فجوة الساعات؟','تقليص نطاق، أو مشاركة خارجية، أو موارد من المجلس'],
   ['متى يُعتمد على عمل طرف آخر؟','بعد تقييم كفاءته وموضوعيته وتوثيق الأساس'],
   ['ما المطلوب في عقد المزود؟','نطاق، معايير، سرية، وصول لأوراق العمل، ملكيتها']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['الساعات المتاحة','إجمالي الساعات × (١ − نسبة الإداري والتدريب)'],
   ['العجز','ساعات الخطة − الساعات المتاحة'],
   ['تكلفة التغطية الخارجية','ساعات العجز × سعر الساعة الخارجي'],
   ['نسبة تغطية الخطة','الساعات المتاحة ÷ ساعات الخطة']]},
]

en = {}
en['title'] = 'Managing internal audit operations and external service providers'
en['sub'] = ('Part 3 · Section A — how the internal audit function is run day to day: a documented methodology, '
             'resource capacity, coordination with other assurance providers, and using an external provider '
             'without transferring responsibility for quality and independence (Standards 9.3, 9.5 and 10.1–10.3).')

en['tree'] = [
 {'t': 'Methodology', 'kids': [
   'A written audit manual and templates',
   'One workflow from planning to report',
   'Analytics and workpaper tools',
   'Methodology makes quality repeatable']},
 {'t': 'Resources', 'kids': [
   'The hour budget and its allocation',
   'Administrative and training time',
   'The engagement schedule and coverage',
   'Risk of losing a key person']},
 {'t': 'External provider', 'kids': [
   'Full outsourcing and co-sourcing',
   'A subject-matter expert for a missing skill',
   'Due diligence before selection',
   'Supervising the provider and reviewing output']},
 {'t': 'Coordination and reliance', 'kids': [
   'External auditor and regulator',
   'Second line functions',
   'Avoiding duplicated work',
   'Conditions for relying on others']},
]

en_s1 = [
 {'type':'p','t':'Running the function is not managing scattered engagements; it is running a permanent project with a methodology, resources, contracts and relationships. The chief audit executive (CAE) is responsible for the team working the same way on every engagement, for resources matching what the plan promised, and for every external party working under supervision rather than instead of it.'},
 {'type':'p','t':'The exam question that repeats: who is responsible? With an external provider or an expert, some execution may move, but responsibility for independence, objectivity, quality and conformance with the Standards stays with the CAE and the board. The provider is a tool, not a substitute for responsibility.'},
 {'type':'note','t':'Rule: methodology prevents auditors from diverging, the budget prevents promises that cannot be delivered, and provider oversight prevents buying a ready-made assurance conclusion with no basis.'},
]

en_s2 = [
 {'type':'h','t':'1) The written methodology'},
 {'type':'p','t':'Methodology is the approved way of working: the audit manual, templates for the engagement plan, programme, workpaper and report, the workflow and approvals, analytics tools, and the documentation and quality rules. A function that depends on each auditor’s judgment produces uneven quality, and the first thing an external quality assessor asks is whether the methodology is documented and actually applied.'},
 {'type':'table','title':'Methodology components and their effect',
  'head':['Component','What it controls','Risk when missing'],
  'rows':[
   ['Audit manual','Terms, steps and responsibilities','Inconsistent practice and uneven quality'],
   ['Templates','Output shape and minimum content','Incomplete workpapers and inconsistent reports'],
   ['Workflow and approvals','Who approves what and when','Bypassed supervision and weak accountability'],
   ['Analytics tools','Data extraction and analysis','Reliance on manual sampling only'],
   ['Documentation rules','What is kept and how','Conclusions with no evidence and lost memory']]},
 {'type':'h','t':'2) Managing resources and time'},
 {'type':'p','t':'The annual budget is built on available hours, not theoretical hours: leave, administrative time, training and meetings are deducted first, then available hours are compared with the plan hours. The gap is closed in only three ways: reduce scope, use external capacity, or ask the board for more resources. Promising coverage beyond available hours is a promise that will be broken.'},
 {'type':'table','title':'A typical budget split',
  'head':['Line','Approximate share','Note'],
  'rows':[
   ['Planned audit engagements','70–75%','Actual risk coverage'],
   ['Unplanned work and advisory','10–15%','Management requests and incidents'],
   ['Management, supervision and training','10–15%','Quality and capability building'],
   ['Follow-up on actions','3–5%','Closing the loop']]},
 {'type':'h','t':'3) The external provider: types and reasons'},
 {'type':'ul','items':[
   'Full outsourcing: an external provider runs the whole function, common in smaller organizations.',
   'Co-sourcing: a provider delivers specific engagements under the function’s supervision.',
   'Subject-matter expert: a skill not available internally, such as information security, valuation, tax or engineering.',
   'Tool or analytics provider: technology, with no transfer of responsibility.',
   'External quality assessor: a different role from delivering engagements.']},
 {'type':'p','t':'There are three legitimate reasons to go outside: a missing specialist skill, a shortage of hours, or a regulatory requirement. The wrong reason is avoiding responsibility, or buying an opinion that supports a position already taken.'},
 {'type':'h','t':'4) Due diligence and provider oversight'},
 {'type':'table','title':'What is checked before the contract and after it',
  'head':['Before the contract','After the contract'],
  'rows':[
   ['Competence and professional accreditation','Conformance with the agreed methodology'],
   ['Independence and conflicts of interest','CAE supervision of the external team'],
   ['Reputation and comparable work','Review of workpapers and deliverables'],
   ['Confidentiality and data protection','Access to and ownership of workpapers'],
   ['Professional indemnity and price','Quality evaluation and feedback']]},
 {'type':'p','t':'Responsibility is not delegated: the provider works within a defined scope and an approved methodology, the CAE reviews its output before the report, and the workpapers are retained. A contract without a workpaper access clause is a material defect, because it blocks supervision and blocks defending the conclusion later.'},
 {'type':'h','t':'5) Coordination and reliance on others'},
 {'type':'p','t':'Internal audit is not the only source of assurance: there is the external auditor, risk management, compliance, internal control, the regulator and quality assessment. Coordination reduces duplicated testing, widens coverage and prevents contradictory messages to the board. Reliance on another party’s work is possible on conditions: assessing its competence and objectivity, the fit of its scope, and documenting the basis for reliance.'},
 {'type':'table','title':'The party and what is coordinated',
  'head':['Party','Focus of coordination'],
  'rows':[
   ['External auditor','Mutual reliance, sharing results, avoiding duplication'],
   ['Risk management','The risk register and plan priorities'],
   ['Compliance','Test results and breach indicators'],
   ['Internal control','Control design and test results'],
   ['Regulator','Requirements and mandatory reporting']]},
]

en_s3 = [
 {'type':'p','t':'Questions here are managerial situations asking for the right decision. The key is three questions: is this work the CAE’s responsibility at all, does going outside address a real gap, and does supervision and documentation stay with the function?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['The CFO suggests a provider that uses its own methodology','Accept after due diligence, on condition of the approved methodology and CAE supervision'],
   ['The provider refuses to share workpapers','Reject the contract: it blocks supervision and defence of the conclusion'],
   ['A request for coverage beyond available hours','Report the options to the board: narrower scope or more resources'],
   ['The external auditor asks for internal test results','Sharing is possible within confidentiality and independence limits, with board agreement'],
   ['No information security expert for a technical engagement','Legitimate use of an expert, with internal supervision'],
   ['A provider promises a report that supports a desired result','A clear conflict of interest: reject and document']]},
 {'type':'p','t':'Where a question asks who is responsible for quality when an external provider is used, the answer is always the CAE. Where it asks for the first step before contracting, the answer is due diligence on competence, independence and confidentiality, not price.'},
]

en_s4 = [
 {'type':'p','t':'An internal audit function at a distribution company: three auditors, an annual budget of 2,400 hours, and an approved plan of 2,100 hours. In the second quarter the board requests an information security engagement, and the team has no technical qualification.'},
 {'type':'table','title':'The CAE’s options',
  'head':['Option','Effect','Verdict'],
  'rows':[
   ['Deliver internally without the skill','Weak report and reputational risk','Rejected'],
   ['Defer another engagement','Less coverage of approved risks','Acceptable with board agreement'],
   ['Co-source with an expert','Skill plus internal supervision','Best'],
   ['Hand it to a provider with no oversight','Loss of responsibility and documentation','Rejected']]},
 {'type':'calc','title':'Hours and the cost of coverage',
  'lines':[
   ['Total annual hours of the function','2,400'],
   ['Administrative, training and leave (23%)','552'],
   ['Hours available for engagements','1,848'],
   ['Approved plan hours','2,100'],
   ['Gap','252 hours'],
   ['Requested information security engagement','220 hours'],
   ['Co-sourcing cost at SAR 450 per hour','SAR 99,000'],
   ['Internal cost per hour','SAR 180'],
   ['Decision','Co-source the information security engagement with internal supervision, and report the remaining 32-hour gap to the board']]},
 {'type':'note','t':'The number that settles the decision is not price alone but hours actually available. A function that promises 2,100 hours of coverage from 1,848 available hours produces late or thin reports, and both are worse than telling the board the truth in advance.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The CAE stays responsible for quality and independence with an external provider.',
   'Going outside has three reasons: skill, hours, regulatory requirement.',
   'Before contracting: due diligence on competence, independence and confidentiality.',
   'After contracting: supervision, review of output, access to workpapers.',
   'A written methodology is what makes quality repeatable.',
   'The budget is built on available hours, not theoretical hours.',
   'Coordination reduces duplication and unifies messages.',
   'Reliance on another party’s work needs assessment and documentation.']},
 {'type':'note','t':'Common mistakes: treating the contract as a transfer of responsibility; choosing a provider on price alone; not retaining the provider’s workpapers; relying on the external auditor’s work without assessment; and promising the board coverage beyond available resources.'},
]

en_s6 = [
 {'type':'p','t':'Running operations means a documented methodology, calculated resources, supervised contracts and coordination with other assurance providers. An external provider adds skill or hours, but it adds neither independence nor a transfer of responsibility: the CAE remains accountable to the board for quality, documentation and conformance.'},
 {'type':'ul','items':[
   'Methodology controls quality before it is measured.',
   'An honest budget protects credibility.',
   'A provider works under supervision, not instead of it.',
   'Coordination widens coverage without duplication.',
   'Documentation is what can be defended later.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Who is responsible when a provider is used?','The CAE; responsibility is not delegated'],
   ['What comes before contracting?','Due diligence on competence, independence, confidentiality'],
   ['When is a provider’s methodology acceptable?','When it conforms to the Standards and is internally supervised'],
   ['How is the budget built?','Available hours = total − administrative, training and leave'],
   ['How is an hour gap handled?','Reduce scope, co-source, or request resources from the board'],
   ['When may another party’s work be relied on?','After assessing competence and objectivity and documenting the basis'],
   ['What must the provider contract contain?','Scope, standards, confidentiality, workpaper access and ownership']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Available hours','Total hours × (1 − administrative and training share)'],
   ['Gap','Plan hours − available hours'],
   ['Cost of external coverage','Gap hours × external hourly rate'],
   ['Plan coverage ratio','Available hours ÷ plan hours']]},
]

mcq_ar = [
 {'q':'من المسؤول عن جودة مهمة نفّذها مقدم خدمة خارجي؟',
  'opts':['المقدم الخارجي وحده','المدير التنفيذي للمراجعة الداخلية والمجلس','المدير المالي','لجنة المخاطر'],
  'a':1,
  'why':'المسؤولية عن الجودة والاستقلالية والالتزام بالمعايير لا تُفوَّض، وتبقى على CAE أمام المجلس.'},
 {'q':'ما أول ما يُفحص قبل التعاقد مع مزود خارجي؟',
  'opts':['السعر','الكفاءة والاستقلالية والسرية','حجم الشركة','عدد العملاء'],
  'a':1,
  'why':'العناية الواجبة تبدأ بالكفاءة والاستقلالية وتعاطي المصالح والسرية، والسعر أحد العوامل لا أولها.'},
 {'q':'المزود يرفض إتاحة أوراق العمل للوظيفة الداخلية. القرار؟',
  'opts':['قبول الأمر','رفض التعاقد أو الشرط لأنه يمنع الإشراف','تقليل الأجر','إبلاغ الجهة التنظيمية'],
  'a':1,
  'why':'بلا وصول إلى أوراق العمل لا يوجد إشراف ولا دفاع عن النتيجة، والعقد يصبح بلا أساس مهني.'},
 {'q':'كيف تُبنى ميزانية ساعات الوظيفة؟',
  'opts':['بعدد المراجعين × أيام العمل','بالساعات المتاحة بعد خصم الإداري والتدريب والإجازات','بعدد المهام المطلوبة','بمقارنة مع المنافسين'],
  'a':1,
  'why':'الساعات المتاحة هي الأساس الواقعي؛ الساعات النظرية تُنتج وعودًا لا تُنفّذ.'},
 {'q':'وظيفة تعهّدت بـ٢١٠٠ ساعة وخطتها تتجاوز ساعاتها المتاحة. الإجراء الصحيح؟',
  'opts':['تنفيذ الخطة كما هي','إبلاغ المجلس بالخيارات: تقليص النطاق أو موارد إضافية','تأجيل كل المهام','إلغاء المهام منخفضة المخاطر دون إبلاغ'],
  'a':1,
  'why':'فجوة الموارد مسألة حوكمة تُعرض على المجلس بخياراتها، لا تُخفى ولا تُحل بتجاوز الساعات.'},
 {'q':'ما الغرض الأساسي من منهجية مكتوبة؟',
  'opts':['إطالة التوثيق','جودة متسقة قابلة للتكرار والمراجعة','تقليل عدد المراجعين','إرضاء الجهة التنظيمية'],
  'a':1,
  'why':'المنهجية تجعل العمل متسقًا وقابلًا للإشراف والتقييم، لا تعتمد على اجتهاد فردي.'},
 {'q':'الاعتماد على عمل المراجع الخارجي يتطلب:',
  'opts':['موافقة المدير المالي','تقييم كفاءته وموضوعيته وملاءمة نطاقه وتوثيق الأساس','عقدًا مكتوبًا فقط','لا شيء، الاعتماد مسموح دائمًا'],
  'a':1,
  'why':'الاعتماد قرار مهني مبني على تقييم الكفاءة والموضوعية والنطاق، ويُوثّق أساسه.'},
 {'q':'أي حالة تُعد سببًا مشروعًا للاستعانة بخبير خارجي؟',
  'opts':['لتأييد نتيجة يريدها المدير المالي','لمهارة تخصصية غير متوفرة داخليًا','لتجنب مسؤولية الإشراف','لتقليل التدريب'],
  'a':1,
  'why':'نقص المهارة التخصصية سبب مشروع؛ أما شراء رأي أو تجنب المسؤولية فتعارض مصالح.'},
]

en_mcq = [
 {'q':'Who is responsible for the quality of an engagement performed by an external provider?',
  'opts':['The provider alone','The CAE and the board','The CFO','The risk committee'],
  'a':1,
  'why':'Responsibility for quality, independence and conformance is not delegated and stays with the CAE before the board.'},
 {'q':'What is examined first before contracting a provider?',
  'opts':['Price','Competence, independence and confidentiality','Company size','Number of clients'],
  'a':1,
  'why':'Due diligence starts with competence, independence, conflicts and confidentiality; price is one factor, not the first.'},
 {'q':'The provider refuses to give the function access to its workpapers. The decision?',
  'opts':['Accept it','Reject the contract or the clause, since it blocks supervision','Reduce the fee','Notify the regulator'],
  'a':1,
  'why':'Without workpaper access there is no supervision and no defence of the conclusion, and the contract has no professional basis.'},
 {'q':'How is the function’s hour budget built?',
  'opts':['Auditors × working days','Available hours after deducting administrative time, training and leave','The number of requested engagements','Comparison with peers'],
  'a':1,
  'why':'Available hours are the realistic base; theoretical hours produce promises that cannot be delivered.'},
 {'q':'A function promised 2,100 hours but its plan exceeds available hours. The right action?',
  'opts':['Deliver the plan as it is','Report the options to the board: narrower scope or more resources','Postpone everything','Cut low-risk engagements silently'],
  'a':1,
  'why':'A resource gap is a governance matter presented to the board with options, not hidden or closed by working beyond capacity.'},
 {'q':'What is the main purpose of a written methodology?',
  'opts':['Longer documentation','Consistent, repeatable and reviewable quality','Fewer auditors','Regulator satisfaction'],
  'a':1,
  'why':'Methodology makes work consistent and open to supervision and evaluation instead of individual judgment.'},
 {'q':'Relying on the external auditor’s work requires:',
  'opts':['CFO approval','Assessing competence, objectivity and scope fit and documenting the basis','A written contract only','Nothing; reliance is always allowed'],
  'a':1,
  'why':'Reliance is a professional judgment based on assessed competence, objectivity and scope, with the basis documented.'},
 {'q':'Which case is a legitimate reason to use an external expert?',
  'opts':['To support a result the CFO wants','For a specialist skill not available internally','To avoid supervision responsibility','To reduce training'],
  'a':1,
  'why':'A missing specialist skill is legitimate; buying an opinion or avoiding responsibility is a conflict of interest.'},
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

d = {'slug':'c3-01','crumb_ar':'الجزء الثالث · القسم أ · الموضوع ١','crumb_en':'Part 3 · Section A · Topic 1',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-01.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
