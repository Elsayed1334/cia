# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الموارد المالية والبشرية والتقنية'
ar['sub'] = ('الجزء الثالث · القسم أ — كيف تُخطَّط موارد وظيفة المراجعة الداخلية وتُطلب وتُدار: '
             'إطار الكفاءات والتوظيف والتطوير والاحتفاظ بالكفاءات، والميزانية والتكلفة، '
             'والموارد التقنية والبيانات (المعايير 8.2 و10.1 و10.2 و10.3).')

ar['tree'] = [
 {'t': 'الموارد البشرية', 'kids': [
   'إطار الكفاءات ومصفوفة المهارات',
   'التوظيف والخلافة ومخاطر الشخص المفتاحي',
   'التطوير المهني المستمر',
   'الأداء والاحتفاظ والتحفيز']},
 {'t': 'الموارد المالية', 'kids': [
   'الميزانية السنوية وبنودها',
   'التكلفة الكاملة للساعة',
   'طلب الموارد من المجلس',
   'الاستعانة الخارجية مقابل التوظيف']},
 {'t': 'الموارد التقنية', 'kids': [
   'أدوات التحليلات واستخراج البيانات',
   'أنظمة إدارة المراجعة وأوراق العمل',
   'الوصول إلى بيانات المنشأة',
   'مخاطر الأمن والسيادة على البيانات']},
 {'t': 'قدرة الاستيعاب', 'kids': [
   'الساعات المنتجة لكل مراجع',
   'الفجوة بين الخطة والقدرة',
   'خطة التعيين والتطوير',
   'قياس الاستغلال والاستفادة']},
]

s1 = [
 {'type':'p','t':'الموارد ليست عدد المراجعين فقط، بل ثلاثة أنواع متكاملة: بشرية (كفاءة وعدد وتطوير)، ومالية (ميزانية وسعر ساعة)، وتقنية (أدوات وبيانات). الوظيفة التي تفتقد أحدها تُنتج عملًا ناقصًا: فريق كفوء بلا وصول إلى البيانات يعمل بالعين، وميزانية بلا أدوات تحليلات تدفع ساعات يدوية أكثر مما توفّر.'},
 {'type':'p','t':'المسؤولية هنا مشتركة بشكل محدد: CAE يقدّر الموارد ويطلبها ويستخدمها بكفاءة، والمجلس يوفرها (المعيار 8.2). فإذا كانت الخطة أكبر من الموارد، فالمسار المهني ليس العمل بلا نهاية، بل تقدير مكتوب وعرض واضح على المجلس: هذا ما يمكن تنفيذه بهذه الموارد، وهذا ما يتطلبه النطاق الكامل.'},
 {'type':'note','t':'قاعدة: القدرة تُحسب بالساعات المنتجة لا بعدد الرؤوس، والتكلفة تُحسب بالساعة الكاملة لا بالراتب وحده.'},
]

s2 = [
 {'type':'h','t':'١) الموارد البشرية: الكفاءة قبل العدد'},
 {'type':'p','t':'إطار الكفاءات يحدد المهارات المطلوبة لكل مستوى: معرفة المعايير، فهم المخاطر والرقابة، التحليلات، التقنية، الكتابة، والتواصل. ويُبنى عليه التوظيف والتوزيع والتطوير والتقييم. مصفوفة مهارات تكشف الفجوة: أي مهارة موجودة عند شخص واحد فقط؟ ومن الذي سيحل مكانه إذا رحل؟'},
 {'type':'table','title':'مكوّنات إدارة الكفاءات',
  'head':['المكوّن','الأداة','الخطر عند الإهمال'],
  'rows':[
   ['تحديد المهارات','إطار كفاءات لكل مستوى','توظيف بلا معيار وتوزيع عشوائي'],
   ['قياس الفجوة','مصفوفة مهارات','مهارة حرجة عند شخص واحد'],
   ['التطوير','خطة تدريب سنوية وساعات معتمدة','توقف التعلم بعد التوظيف'],
   ['الخلافة','مرشح بديل لكل دور حرج','توقف الوظيفة عند الاستقالة'],
   ['الأداء','تقييم على الجودة والدقة والتواصل','بقاء الضعيف ورحيل الجيد']]},
 {'type':'p','t':'التطوير المهني المستمر ليس رفاهية: التخصصات تتغير (تحليلات، أمن سيبراني، استدامة، ذكاء اصطناعي)، والمراجع الذي توقف تعلمه قبل ثلاث سنوات يقيس اليوم بمنطق قديم. والدورات وحدها لا تكفي؛ التعلم يحدث في المهام الجديدة، والمراجعة الإشرافية، والمشاركة في تقييم الجودة.'},
 {'type':'h','t':'٢) المالية: من الميزانية إلى سعر الساعة'},
 {'type':'p','t':'الميزانية تشمل الرواتب والمزايا، والتدريب، والأدوات والتراخيص، والسفر، والاستعانة الخارجية، وتقييم الجودة الخارجي. وتُحسب التكلفة الكاملة للساعة بقسمة التكلفة السنوية الكاملة للوظيفة على الساعات المنتجة، وهو رقم يُستخدم في مقارنة «التنفيذ الداخلي» بـ«الاستعانة الخارجية».'},
 {'type':'table','title':'بنود التكلفة الشائعة',
  'head':['البند','طبيعة التكلفة','ملاحظة'],
  'rows':[
   ['الرواتب والمزايا','ثابتة','أكبر بند عادة'],
   ['التدريب والشهادات','شبه ثابتة','استثمار في الكفاءة'],
   ['التراخيص والأدوات','شبه ثابتة','لكل مستخدم غالبًا'],
   ['الاستعانة الخارجية','متغيرة','تُستخدم عند نقص الكفاءة أو الساعات'],
   ['تقييم الجودة الخارجي','دورية','كل خمس سنوات على الأقل']]},
 {'type':'h','t':'٣) التقنية والبيانات'},
 {'type':'ul','items':[
   'أدوات تحليل البيانات: استخراج وتحويل ومقارنة مجموعات كاملة بدل العينات اليدوية.',
   'نظام إدارة المراجعة: تخطيط، أوراق عمل، تتبع التوصيات، تقارير الإدارة.',
   'الوصول إلى بيانات المنشأة: صلاحية قراءة مباشرة أو عبر نسخة، مع ضوابط.',
   'أدوات التصور والخرائط: لفهم العمليات وإظهار النتائج.',
   'الأمن والسيادة على البيانات: من يملك البيانات، وأين تُخزَّن، ومن يراها.']},
 {'type':'p','t':'التقنية تغيّر توزيع الساعات لا عددها فقط: اختبار ١٠٠٪ من الحركات قد يكون أسرع من عينة يدوية إذا كانت البيانات متاحة نظيفة. لكن الأداة بلا مهارة تُنتج مخرجات كثيرة بلا استنتاج؛ لذلك يُقاس الاستثمار التقني بقدرته على تحسين التغطية أو تقليل الوقت، لا بعدد التراخيص.'},
 {'type':'h','t':'٤) قدرة الاستيعاب والفجوة'},
 {'type':'table','title':'حساب القدرة',
  'head':['العنصر','الحساب'],
  'rows':[
   ['الساعات المنتجة لكل مراجع','ساعات العمل − إجازات − إداري − تدريب'],
   ['قدرة الفريق','عدد المراجعين × الساعات المنتجة'],
   ['الفجوة','ساعات الخطة − قدرة الفريق'],
   ['الاستغلال','الساعات المشحونة على المهام ÷ الساعات المنتجة']]},
 {'type':'p','t':'الاستغلال المستهدف ليس ١٠٠٪: نسبة ٧٥–٨٥٪ واقعية، والباقي للتطوير والإدارة والطلبات الطارئة. أما الاستغلال المنخفض (٦٠٪) فيعني طاقة مهدورة، والاستغلال فوق ٩٥٪ يعني احتراقًا وتأخيرًا في التطوير والتوثيق.'},
]

s3 = [
 {'type':'p','t':'الأسئلة تُعطى كطلب موارد أو فجوة قدرة، والمطلوب القرار المهني. المفتاح: هل الفجوة مؤقتة أم هيكلية؟ المؤقتة تُعالج باستعانة خارجية أو إعادة ترتيب أولويات، والهيكلية بطلب وظائف جديدة من المجلس مع مبرر مخاطري.'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['مهارة تحليلات غير موجودة في الفريق','تدريب أو استعانة بخبير، لا تجاهل الأداة'],
   ['استقالة المراجع الوحيد المؤهل في أمن المعلومات','خطة خلافة وتغطية مؤقتة خارجية وتوثيق المعرفة'],
   ['طلب زيادة مراجعين','عرض الفجوة بالمخاطر غير المغطاة والساعات، لا بعدد الأشخاص'],
   ['ميزانية الأدوات تُخفَّض','تقدير أثر التخفيض على التغطية والوقت وإبلاغ المجلس'],
   ['الاستغلال ٩٧٪ لثلاثة أرباع','مؤشر خطر جودة: إعادة توزيع وتخفيف حمل'],
   ['طلب الإدارة ربطًا مباشرًا بقاعدة البيانات','موافقة مع ضوابط وصول وتوثيق ومراجعة صلاحيات']]},
 {'type':'p','t':'في أسئلة «كيف يُطلب المزيد من الموارد؟» الجواب دائمًا: بمبرر مخاطري وبيانات تغطية، لا بشكوى من الحمل. وفي أسئلة «متى تُستخدم الاستعانة الخارجية؟» الجواب: عند نقص مهارة أو ساعات، لا لتجنب المسؤولية.'},
]

s4 = [
 {'type':'p','t':'فريق من خمسة مراجعين، لكل منهم ١٨٠٠ ساعة سنوية إجمالية، ونسبة الوقت المنتج ٧٨٪. الخطة المعتمدة تحتاج ٧٬٢٠٠ ساعة. هناك وظيفة شاغرة واحدة سيتم تعيينها في بداية الربع الثالث، والفريق بحاجة إلى تدريب تحليلات بـ٢٤٠ ساعة.'},
 {'type':'calc','title':'حساب القدرة والفجوة',
  'lines':[
   ['الساعات الإجمالية للفريق (٥ × ١٨٠٠)','٩٬٠٠٠'],
   ['نسبة الوقت المنتج','٧٨٪'],
   ['القدرة المنتجة','٧٬٠٢٠ ساعة'],
   ['ساعات الخطة المعتمدة','٧٬٢٠٠'],
   ['الفجوة قبل التعيين','١٨٠ ساعة'],
   ['الوظيفة الشاغرة (نصف سنة × ١٨٠٠ × ٧٨٪)','٧٠٢ ساعة'],
   ['القدرة بعد التعيين في الربع الثالث','٧٬٧٢٢ ساعة'],
   ['الفائض بعد التعيين','٥٢٢ ساعة'],
   ['تدريب التحليلات المطلوب','٢٤٠ ساعة'],
   ['القرار','تغطية الفجوة الأولى باستعانة خارجية محدودة، والتعيين في الربع الثالث مع تخصيص ٢٤٠ ساعة تدريب داخل الفائض']]},
 {'type':'note','t':'لاحظ أن الفجوة لا تُحل بالتعيين وحده: التعيين المتأخر لا ينتج ساعات بأثر رجعي، ولذلك تُغطى الفترة الأولى مؤقتًا. هذا هو الفرق بين خطة موارد وبين أمنية.'},
]

s5 = [
 {'type':'ul','items':[
   'الموارد ثلاثة أنواع: بشرية ومالية وتقنية، ولا يُغني أحدها عن الآخر.',
   'القدرة = عدد المراجعين × الساعات المنتجة، لا عدد الرؤوس.',
   'إطار الكفاءات أساس التوظيف والتطوير والتقييم.',
   'مخاطر الشخص المفتاحي تُدار بخطة خلافة وتوثيق معرفة.',
   'التكلفة الكاملة للساعة تُقارن بها الاستعانة الخارجية.',
   'الاستغلال المستهدف ٧٥–٨٥٪؛ الأعلى مؤشر خطر جودة.',
   'طلب الموارد يُقدَّم بمبرر مخاطري وبيانات تغطية.',
   'التقنية تُقاس بأثرها على التغطية والوقت.']},
 {'type':'note','t':'أخطاء شائعة: حساب القدرة بعدد المراجعين؛ تجاهل الوقت الإداري والتدريبي؛ شراء أداة بلا تدريب؛ ترك مهارة حرجة عند شخص واحد؛ وطلب موارد بلا بيانات فجوة.'},
]

s6 = [
 {'type':'p','t':'الموارد تُدار بحساب: كفاءات محددة ومقاسة، وقدرة بالساعات المنتجة، وتكلفة كاملة للساعة، وأدوات وبيانات متاحة. والطلب من المجلس يكون بعرض الفجوة وأثرها على التغطية، لا بالحمل والشكوى. الفريق الكفوء بلا بيانات يعمل أعمى، والأداة بلا مهارة تُنتج ضجيجًا.'},
 {'type':'ul','items':[
   'الكفاءة تُخطَّط قبل التوظيف.',
   'القدرة تُحسب بالساعات.',
   'الفجوة تُعرض على المجلس بخياراتها.',
   'التقنية استثمار يُقاس أثره.',
   'الخلافة تحمي استمرارية الوظيفة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُحسب القدرة؟','مراجعون × ساعات منتجة لكل مراجع'],
   ['ما الساعات المنتجة؟','الإجمالي − إجازات − إداري − تدريب'],
   ['ما الاستغلال الصحي؟','٧٥–٨٥٪ من الساعات المنتجة'],
   ['كيف تُقارن الاستعانة الخارجية بالداخل؟','تكلفة الساعة الكاملة داخليًا مقابل سعر الساعة الخارجي'],
   ['كيف يُطلب التمويل؟','فجوة موثقة + مخاطر غير مغطاة + خيارات'],
   ['ما شرط الاعتماد على أداة تحليلات؟','بيانات متاحة وتدريب وضوابط وصول'],
   ['ما علاج مخاطر الشخص المفتاحي؟','خلافة + توثيق + تغطية مؤقتة']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['الساعات المنتجة لكل مراجع','ساعات العمل × نسبة الإنتاجية'],
   ['قدرة الفريق','العدد × الساعات المنتجة'],
   ['الفجوة','ساعات الخطة − القدرة'],
   ['تكلفة الساعة','التكلفة السنوية الكاملة ÷ الساعات المنتجة'],
   ['أثر تعيين متأخر','ساعات × نسبة الإنتاجية × نسبة السنة المتبقية']]},
]

en = {}
en['title'] = 'Financial, human and technology resources'
en['sub'] = ('Part 3 · Section A — how the internal audit function’s resources are planned, requested and managed: '
             'the competency framework, staffing, development and retention, the budget and cost per hour, '
             'and technology and data resources (Standards 8.2, 10.1, 10.2 and 10.3).')

en['tree'] = [
 {'t': 'Human resources', 'kids': [
   'A competency framework and skills matrix',
   'Hiring, succession and key-person risk',
   'Continuing professional development',
   'Performance, retention and motivation']},
 {'t': 'Financial resources', 'kids': [
   'The annual budget and its lines',
   'Full cost per audit hour',
   'Requesting resources from the board',
   'Outsourcing versus hiring']},
 {'t': 'Technology resources', 'kids': [
   'Analytics and data extraction tools',
   'Audit management and workpaper systems',
   'Access to organizational data',
   'Data security and sovereignty risks']},
 {'t': 'Capacity', 'kids': [
   'Productive hours per auditor',
   'The gap between plan and capacity',
   'A hiring and development plan',
   'Measuring utilization']},
]

en_s1 = [
 {'type':'p','t':'Resources are not only headcount; they are three connected kinds: human (competence, numbers, development), financial (budget and cost per hour) and technology (tools and data). A function missing one of them produces incomplete work: a competent team without data access works by eye, and a budget without analytics tools pays for manual hours that cost more than the tool.'},
 {'type':'p','t':'Responsibility is split specifically: the CAE estimates, requests and uses resources efficiently, and the board provides them (Standard 8.2). When the plan is bigger than the resources, the professional path is not endless unpaid effort but a documented estimate and a clear presentation to the board: this is what these resources can deliver, and this is what full scope requires.'},
 {'type':'note','t':'Rule: capacity is counted in productive hours, not heads, and cost is counted per full hour, not per salary.'},
]

en_s2 = [
 {'type':'h','t':'1) Human resources: competence before numbers'},
 {'type':'p','t':'A competency framework sets the skills required at each level: knowledge of the Standards, risk and control understanding, analytics, technology, writing and communication. Hiring, assignment, development and evaluation are all built on it. A skills matrix exposes the gap: which skill exists in only one person, and who steps in if that person leaves?'},
 {'type':'table','title':'Elements of competency management',
  'head':['Element','Tool','Risk when ignored'],
  'rows':[
   ['Defining skills','A competency framework per level','Hiring without a standard and random assignment'],
   ['Measuring the gap','A skills matrix','A critical skill held by one person'],
   ['Development','An annual training plan with CPD hours','Learning stops after hiring'],
   ['Succession','A named backup for each critical role','The function stalls on a resignation'],
   ['Performance','Evaluation on quality, accuracy and communication','Weak staff stay and strong staff leave']]},
 {'type':'p','t':'Continuing development is not a luxury: specialties change (analytics, cyber, sustainability, AI), and an auditor who stopped learning three years ago measures today with an outdated logic. Courses alone are not enough; learning happens in new engagements, supervisory review and participation in quality assessment.'},
 {'type':'h','t':'2) Finance: from budget to cost per hour'},
 {'type':'p','t':'The budget covers salaries and benefits, training, tools and licences, travel, external providers and the external quality assessment. Full cost per hour is the function’s total annual cost divided by productive hours, and that number is what an in-house versus outsourced comparison uses.'},
 {'type':'table','title':'Common cost lines',
  'head':['Line','Cost behaviour','Note'],
  'rows':[
   ['Salaries and benefits','Fixed','Usually the largest line'],
   ['Training and certifications','Semi-fixed','An investment in competence'],
   ['Licences and tools','Semi-fixed','Often per user'],
   ['External providers','Variable','Used for a skill or hour gap'],
   ['External quality assessment','Periodic','At least every five years']]},
 {'type':'h','t':'3) Technology and data'},
 {'type':'ul','items':[
   'Data analytics tools: extract, transform and compare whole populations instead of manual samples.',
   'An audit management system: planning, workpapers, action tracking and management reporting.',
   'Access to organizational data: direct read access or an extract, with controls.',
   'Visualization and process mapping tools to understand flows and present results.',
   'Data security and sovereignty: who owns the data, where it is stored and who can see it.']},
 {'type':'p','t':'Technology changes how hours are distributed, not only how many: testing 100% of transactions can be faster than a manual sample when the data is accessible and clean. But a tool without skill produces volume without conclusions, so a technology investment is measured by better coverage or less time, not by the number of licences.'},
 {'type':'h','t':'4) Capacity and the gap'},
 {'type':'table','title':'Capacity arithmetic',
  'head':['Element','Calculation'],
  'rows':[
   ['Productive hours per auditor','Working hours − leave − administrative − training'],
   ['Team capacity','Auditors × productive hours'],
   ['Gap','Plan hours − team capacity'],
   ['Utilization','Hours charged to engagements ÷ productive hours']]},
 {'type':'p','t':'Target utilization is not 100%: 75–85% is realistic, with the rest for development, management and unplanned requests. Low utilization (60%) means wasted capacity, while above 95% means burnout and delayed development and documentation.'},
]

en_s3 = [
 {'type':'p','t':'Questions arrive as a resource request or a capacity gap and ask for the professional decision. The key: is the gap temporary or structural? A temporary gap is handled with limited external capacity or reprioritization; a structural one with a request to the board for positions, justified by risk.'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['No analytics skill in the team','Train or use an expert; do not ignore the tool'],
   ['The only information security auditor resigns','A succession plan, temporary external coverage and knowledge capture'],
   ['A request for more auditors','Present the gap in uncovered risk and hours, not in headcount'],
   ['The tools budget is cut','Assess the effect on coverage and time and report to the board'],
   ['Utilization at 97% for three quarters','A quality risk indicator: redistribute and relieve load'],
   ['Management offers direct database access','Accept with access controls, documentation and permission reviews']]},
 {'type':'p','t':'On questions about how to request more resources, the answer is always a risk-based case with coverage data, not a complaint about workload. On when to use an external provider, the answer is a missing skill or hours, not avoiding responsibility.'},
]

en_s4 = [
 {'type':'p','t':'A team of five auditors, each with 1,800 total annual hours and a 78% productive ratio. The approved plan needs 7,200 hours. One position is vacant and will be filled at the start of the third quarter, and the team needs 240 hours of analytics training.'},
 {'type':'calc','title':'Capacity and the gap',
  'lines':[
   ['Total team hours (5 × 1,800)','9,000'],
   ['Productive ratio','78%'],
   ['Productive capacity','7,020 hours'],
   ['Approved plan hours','7,200'],
   ['Gap before the hire','180 hours'],
   ['The vacancy (half a year × 1,800 × 78%)','702 hours'],
   ['Capacity after the Q3 hire','7,722 hours'],
   ['Surplus after the hire','522 hours'],
   ['Analytics training required','240 hours'],
   ['Decision','Cover the early gap with limited external capacity, hire in Q3 and fund the 240 training hours from the surplus']]},
 {'type':'note','t':'Note that the gap is not solved by hiring alone: a late hire produces no hours retroactively, so the first period is covered temporarily. That is the difference between a resource plan and a wish.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Resources come in three kinds: human, financial and technology; none replaces another.',
   'Capacity = auditors × productive hours, not headcount.',
   'The competency framework underpins hiring, development and evaluation.',
   'Key-person risk is managed with succession and knowledge capture.',
   'Full cost per hour is the basis for comparing with external providers.',
   'Target utilization is 75–85%; higher is a quality risk indicator.',
   'Resource requests are made with a risk case and coverage data.',
   'Technology is measured by its effect on coverage and time.']},
 {'type':'note','t':'Common mistakes: counting capacity by headcount; ignoring administrative and training time; buying a tool with no training; leaving a critical skill with one person; and requesting resources with no gap data.'},
]

en_s6 = [
 {'type':'p','t':'Resources are managed with arithmetic: defined and measured competencies, capacity in productive hours, full cost per hour, and accessible tools and data. The request to the board presents the gap and its coverage effect rather than workload complaints. A competent team without data works blind, and a tool without skill produces noise.'},
 {'type':'ul','items':[
   'Competence is planned before hiring.',
   'Capacity is counted in hours.',
   'The gap goes to the board with options.',
   'Technology is an investment measured by effect.',
   'Succession protects continuity.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is capacity calculated?','Auditors × productive hours per auditor'],
   ['What are productive hours?','Total − leave − administrative − training'],
   ['What is healthy utilization?','75–85% of productive hours'],
   ['How is outsourcing compared with in-house?','Full internal cost per hour versus the external hourly rate'],
   ['How is funding requested?','A documented gap, uncovered risks and options'],
   ['What is required before relying on an analytics tool?','Accessible data, training and access controls'],
   ['What treats key-person risk?','Succession, documentation and temporary coverage']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Productive hours per auditor','Working hours × productivity ratio'],
   ['Team capacity','Headcount × productive hours'],
   ['Gap','Plan hours − capacity'],
   ['Cost per hour','Total annual cost ÷ productive hours'],
   ['Effect of a late hire','Hours × productivity ratio × remaining share of the year']]},
]

mcq_ar = [
 {'q':'كيف تُحسب قدرة فريق المراجعة؟',
  'opts':['عدد المراجعين','عدد المراجعين × الساعات المنتجة لكل مراجع','عدد المهام المخططة','إجمالي ساعات العمل'],
  'a':1,
  'why':'القدرة الحقيقية هي الساعات المنتجة بعد خصم الإجازات والإداري والتدريب، مضروبة في عدد المراجعين.'},
 {'q':'مهارة حرجة موجودة عند مراجع واحد فقط. ما الإجراء الوقائي؟',
  'opts':['زيادة راتبه فقط','خطة خلافة وتوثيق المعرفة وتغطية مؤقتة','تجنب استخدام المهارة','توظيف خبير دائمًا'],
  'a':1,
  'why':'مخاطر الشخص المفتاحي تُدار بالخلافة وتوثيق المعرفة وتغطية مؤقتة، لا بالاعتماد على شخص واحد.'},
 {'q':'ما الاستغلال الصحي للساعات المنتجة؟',
  'opts':['٥٠٪','٧٥–٨٥٪','٩٥–١٠٠٪','لا يهم'],
  'a':1,
  'why':'٧٥–٨٥٪ يترك مساحة للتطوير والإدارة والطلبات الطارئة، وفوق ٩٥٪ مؤشر احتراق وتأخير توثيق.'},
 {'q':'كيف يُقدَّم طلب زيادة الموارد للمجلس؟',
  'opts':['بشكوى من الحمل','بفجوة موثقة ومخاطر غير مغطاة وخيارات','بمقارنة مع شركات أخرى','بطلب مباشر بلا مبرر'],
  'a':1,
  'why':'المجلس يوافق على مخاطر وتغطية، لا على شعور بالحمل؛ الفجوة الموثقة هي المبرر المهني.'},
 {'q':'ما الذي يُميّز الاستثمار التقني الناجح؟',
  'opts':['عدد التراخيص','تحسين التغطية أو تقليل الوقت','حداثة الأداة','رضا المورد'],
  'a':1,
  'why':'القيمة تُقاس بالأثر على التغطية والوقت وجودة الاستنتاج، لا بامتلاك الأداة.'},
 {'q':'ما فائدة إطار الكفاءات؟',
  'opts':['إطالة الوصف الوظيفي','أساس للتوظيف والتوزيع والتطوير والتقييم','تقليل الرواتب','إرضاء الموارد البشرية'],
  'a':1,
  'why':'الإطار يحوّل إدارة الفريق من الاجتهاد إلى معيار واضح يُقاس عليه كل شيء.'},
 {'q':'التكلفة الكاملة للساعة تُستخدم أساسًا في:',
  'opts':['تسعير خدمات للغير','مقارنة التنفيذ الداخلي بالاستعانة الخارجية','حساب الضرائب','تقييم الميزانية فقط'],
  'a':1,
  'why':'مقارنة الخيارات تحتاج تكلفة ساعة داخلية كاملة تشمل الرواتب والمزايا والأدوات والإدارة.'},
 {'q':'تعيين مراجع جديد في الربع الثالث يعني:',
  'opts':['سد فجوة السنة كلها','سد جزء من الفجوة من تاريخ التعيين فقط','لا أثر على القدرة','زيادة فورية في الساعات المنتجة'],
  'a':1,
  'why':'الساعات لا تُنتج بأثر رجعي؛ التعيين المتأخر يحتاج تغطية مؤقتة للفترة السابقة.'},
]

en_mcq = [
 {'q':'How is audit team capacity calculated?',
  'opts':['Headcount','Headcount × productive hours per auditor','Planned engagements','Total working hours'],
  'a':1,
  'why':'Real capacity is productive hours after leave, administrative time and training, multiplied by headcount.'},
 {'q':'A critical skill sits with one auditor. What is the preventive action?',
  'opts':['Raise their salary only','A succession plan, knowledge capture and temporary coverage','Avoid using the skill','Always hire an expert'],
  'a':1,
  'why':'Key-person risk is managed with succession, documentation and temporary coverage, not by depending on one person.'},
 {'q':'What is healthy utilization of productive hours?',
  'opts':['50%','75–85%','95–100%','It does not matter'],
  'a':1,
  'why':'75–85% leaves room for development, management and unplanned requests; above 95% signals burnout and delayed documentation.'},
 {'q':'How is a request for more resources presented to the board?',
  'opts':['As a workload complaint','As a documented gap, uncovered risks and options','As a peer comparison','As a request with no basis'],
  'a':1,
  'why':'The board approves risk and coverage, not a feeling about workload; a documented gap is the professional case.'},
 {'q':'What marks a successful technology investment?',
  'opts':['Number of licences','Better coverage or less time','How new the tool is','Provider satisfaction'],
  'a':1,
  'why':'Value is measured by the effect on coverage, time and conclusion quality, not by owning the tool.'},
 {'q':'What is the use of a competency framework?',
  'opts':['A longer job description','A basis for hiring, assignment, development and evaluation','Lower salaries','HR satisfaction'],
  'a':1,
  'why':'The framework replaces judgment-based team management with a clear standard everything is measured against.'},
 {'q':'Full cost per hour is mainly used to:',
  'opts':['Price services to outsiders','Compare in-house delivery with outsourcing','Calculate tax','Evaluate the budget only'],
  'a':1,
  'why':'Comparing options needs a full internal hourly cost including salaries, benefits, tools and management.'},
 {'q':'Hiring an auditor in the third quarter means:',
  'opts':['The full-year gap is closed','Part of the gap is closed from the hire date only','No effect on capacity','An immediate rise in productive hours'],
  'a':1,
  'why':'Hours are not produced retroactively; a late hire needs temporary coverage for the earlier period.'},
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

d = {'slug':'c3-02','crumb_ar':'الجزء الثالث · القسم أ · الموضوع ٢','crumb_en':'Part 3 · Section A · Topic 2',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-02.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
