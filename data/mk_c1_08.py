# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الضوابط الداخلية: الأنواع والتصميم والفعالية'
ar['sub'] = ('الجزء الأول · القسم ج — غرض الضوابط، أنواعها (وقائية وكاشفة وتصحيحية وتوجيهية، يدوية وآلية)، '
             'إطار COSO بمكوناته الخمسة، الفرق بين التصميم والفعالية التشغيلية والكفاءة، '
             'وكيف يختبر المراجع الداخلي ضابطًا ويحكم عليه.')

ar['tree'] = [
 {'t': 'غرض الضوابط', 'kids': [
   'تقليل المخاطر إلى مستوى مقبول',
   'حماية الأصول ودقة المعلومات',
   'الالتزام بالسياسات والقوانين',
   'تحقيق الأهداف التشغيلية']},
 {'t': 'أنواع الضوابط', 'kids': [
   'وقائية: تمنع الخطأ قبل حدوثه',
   'كاشفة: تكتشفه بعد حدوثه',
   'تصحيحية: تعالج الأثر',
   'توجيهية: توجّه السلوك (سياسات وتدريب)',
   'يدوية مقابل آلية']},
 {'t': 'إطار COSO', 'kids': [
   'بيئة الرقابة',
   'تقييم المخاطر',
   'أنشطة الرقابة',
   'المعلومات والتواصل',
   'أنشطة المتابعة']},
 {'t': 'التصميم والفعالية والكفاءة', 'kids': [
   'التصميم: هل يعالج الضابط الخطر بطبيعته؟',
   'الفعالية التشغيلية: هل يعمل كما صُمم؟',
   'الكفاءة: هل التكلفة أقل من المنفعة؟']},
 {'t': 'اختبار الضوابط', 'kids': [
   'فهم التصميم عبر مقابلة ومراجعة مستندات',
   'السير الإجرائي (walkthrough)',
   'اختبار عينة أو إعادة تنفيذ',
   'تقييم الانحرافات وأثرها']},
]

s1 = [
 {'type':'p','t':'الضابط الداخلي ليس ورقة توقيع، بل إجراء يقلل احتمال خطأ أو أثره. حين يقول المراجع «الضابط فعّال» فهو يقول ثلاثة أشياء: إنه مصمم لمعالجة الخطر فعلًا، وإنه يعمل كما صُمم في الفترة، وإن تكلفته معقولة مقابل الخطر الذي يخفضه.'},
 {'type':'p','t':'الخطأ الأشهر هو الخلط بين وجود الضابط وفعاليته: وجود توقيع مدير على أمر شراء ضابط وقائي، لكنه لا يعني أن المدير يفحص قبل التوقيع. الفعالية تُختبر، ولا تُفترض من وجود الإجراء.'},
 {'type':'note','t':'قاعدة: التصميم يُقيَّم بالسؤال «هل يعالج هذا الضابط الخطر؟»، والفعالية بالسؤال «هل عمل فعلًا في كل الحالات أو معظمها؟»، والكفاءة بالسؤال «هل تكلفته أقل من الخطر الذي يمنعه؟».'},
]

s2 = [
 {'type':'h','t':'١) غرض الضوابط وأنواعها'},
 {'type':'table','title':'نوع الضابط، أمثلة، وحدوده',
  'head':['النوع','أمثلة','حدوده'],
  'rows':[
   ['وقائي','فصل المهام، صلاحيات الاعتماد، التحقق قبل الصرف','لا يكشف ما تجاوزه، وقد يُتجاوَز بالاستثناءات'],
   ['كاشف','مطابقات بنكية، تقارير استثناءات، مراجعة مشرف','يكتشف بعد الحدوث ويحتاج متابعة'],
   ['تصحيحي','إصلاح الخطأ، استرداد مبلغ، تعديل رصيد','يعالج الأثر لا السبب'],
   ['توجيهي','سياسات، تدريب، تعليمات عمل','يعتمد على الالتزام ولا يُنفّذ تلقائيًا'],
   ['يدوي','مراجعة موظف، توقيع','عرضة للخطأ البشري والتحايل'],
   ['آلي','تحقق نظام، مطابقة تلقائية، صلاحيات وصول','يعتمد على سلامة الإعداد والبيانات']]},
 {'type':'h','t':'٢) إطار COSO: المكونات الخمسة'},
 {'type':'ol','items':[
   'بيئة الرقابة: النزاهة والكفاءة والهيكل والسلطة والمسؤولية.',
   'تقييم المخاطر: تحديد المخاطر وتحليلها وربطها بالأهداف.',
   'أنشطة الرقابة: الإجراءات التي تخفض المخاطر (فصل مهام، اعتمادات، مطابقات).',
   'المعلومات والتواصل: تدفق معلومات موثوقة داخلية وخارجية.',
   'أنشطة المتابعة: تقييمات مستمرة أو منفصلة لفعالية الضوابط.']},
 {'type':'p','t':'ملاحظة للامتحان: المراجعة الداخلية تقيّم المكونات الخمسة، لكنها لا تُنشئها. وضع سياسة فصل المهام مسؤولية الإدارة، وتقييمها مسؤولية المراجع.'},
 {'type':'h','t':'٣) التصميم والفعالية والكفاءة'},
 {'type':'table','title':'الأسئلة الثلاثة',
  'head':['البُعد','السؤال','دليل الحكم'],
  'rows':[
   ['التصميم','هل يعالج الضابط الخطر بطبيعته؟','تحليل الخطر، خريطة العملية، مقابلة المالك'],
   ['الفعالية التشغيلية','هل عمل كما صُمم خلال الفترة؟','عينة، إعادة تنفيذ، ملاحظة مباشرة'],
   ['الكفاءة','هل تكلفة الضابط أقل من الخطر الذي يخفضه؟','مقارنة تكلفة التشغيل بالخسارة المتوقعة']]},
 {'type':'h','t':'٤) كيف يُختبر الضابط'},
 {'type':'ul','items':[
   'فهم التصميم: من ينفّذ، ومتى، وما الدليل الذي ينتج، ومن يراجعه.',
   'السير الإجرائي: تتبع معاملة واحدة من البداية للنهاية.',
   'اختبار الفعالية: عينة مناسبة لتكرار الضابط (يومي، شهري، لكل معاملة).',
   'إعادة التنفيذ: إجراء الضابط مرة أخرى ومقارنة النتيجة.',
   'تقييم الانحرافات: هل هي حالات فردية أم نمط عام؟ وما أثرها؟']},
]

s3 = [
 {'type':'p','t':'في الأسئلة يُعطى وصف ضابط ويُسأل: هل التصميم كافٍ؟ هل الفعالية مثبتة؟ والجواب يعتمد على طبيعة الخطر ومستوى التكرار. ضابط شهري لا يُختبر بعينة معاملات يومية، وضابط آلي يُختبر بفحص الإعدادات والاستثناءات.'},
 {'type':'table','title':'حجم العينة الإرشادي حسب تكرار الضابط',
  'head':['تكرار الضابط','عدد الحالات سنويًا','حجم عينة إرشادي'],
  'rows':[
   ['سنوي','١','١'],
   ['ربع سنوي','٤','٢'],
   ['شهري','١٢','٢ إلى ٤'],
   ['أسبوعي','٥٢','٥ إلى ٩'],
   ['يومي','٢٥٠','١٥ إلى ٢٥'],
   ['لكل معاملة','آلاف','٢٥ إلى ٦٠ مع تقييم إحصائي']]},
 {'type':'p','t':'انحراف واحد في ضابط يومي لا يعني بالضرورة فشلًا، لكنه يستوجب توسيع العينة وفهم السبب. انحرافان أو ثلاثة في عينة صغيرة يشيران إلى نمط فشل في التصميم أو التشغيل.'},
]

s4 = [
 {'type':'p','t':'شركة توزيع: ضابط الاعتماد على أوامر الشراء يتطلب توقيع مدير المشتريات ومدير المالية فوق ٥٠ ألف ريال. الاختبار أظهر ٤ أوامر شراء بقيمة ١٨٠ ألفًا موقعة من مدير واحد فقط، و٥ حالات لم تُرفق بعرض أسعار، ومطابقة بنكية شهرية متأخرة ١٥ يومًا في ٧ أشهر من ١٢.'},
 {'type':'table','title':'الضابط والنتيجة والحكم',
  'head':['الضابط','النتيجة','الحكم'],
  'rows':[
   ['اعتماد مزدوج فوق ٥٠ ألفًا','٤ من ٤٠ حالة بلا اعتماد ثانٍ (١٠٪)','انحراف جوهري: ضعف في الفعالية التشغيلية'],
   ['إرفاق عروض أسعار','٥ من ٤٠ بلا عروض (١٢٫٥٪)','فشل في ضابط المنافسة'],
   ['مطابقة بنكية شهرية','٧ من ١٢ متأخرة','ضعف انتظام يقلل قيمة الضابط الكاشف']]},
 {'type':'calc','title':'أثر الانحراف بالأرقام',
  'lines':[
   ['قيمة العينة','٤٠ أمر شراء'],
   ['إجمالي قيمة العينة','٤٬٨٠٠٬٠٠٠ ريال'],
   ['الحالات بلا اعتماد ثانٍ','٤ حالات'],
   ['قيمة الحالات غير المعتمدة','٧٢٠٬٠٠٠ ريال'],
   ['نسبة الانحراف من قيمة العينة','١٥٪'],
   ['معدل الانحراف المتوقع على المجتمع (٢٤٠ أمرًا)','٢٤ أمرًا بقيمة ≈ ٤٫٣ مليون'],
   ['القرار','نتيجة عالية المخاطر تُبلغ لجنة المراجعة مع توصية بضابط آلي']]},
 {'type':'p','t':'التوصية الصحيحة ليست «التنبيه على الموظفين»، بل ضابط آلي: منع النظام إصدار أمر شراء فوق ٥٠ ألفًا بلا اعتماد ثانٍ، مع تقرير استثناءات شهري يراجعه مشرف مستقل. الضابط الآلي يمنع التجاوز، والتقرير يكشف محاولاته.'},
 {'type':'note','t':'لاحظ الفرق بين التوصية الضعيفة (توعية) والتوصية الفعالة (ضابط آلي + رقابة كاشفة). أسئلة CIA تفضّل الإجراء الذي يغيّر التصميم لا الذي يعظ الأفراد.'},
]

s5 = [
 {'type':'ul','items':[
   'غرض الضوابط: تقليل الخطر إلى مستوى مقبول، لا إلغاؤه.',
   'الأنواع: وقائي، كاشف، تصحيحي، توجيهي؛ يدوي وآلي.',
   'COSO: بيئة رقابة، تقييم مخاطر، أنشطة رقابة، معلومات وتواصل، متابعة.',
   'التصميم يعالج الخطر، والفعالية تُختبر، والكفاءة تُقاس بالتكلفة والمنفعة.',
   'العينة تتبع تكرار الضابط لا حجم الشركة.',
   'انحراف واحد يستوجب توسيعًا؛ نمط الانحرافات نتيجة.',
   'التوصية الجيدة تغيّر التصميم (آلي أو فصل مهام)، لا توعية فقط.']},
 {'type':'note','t':'أخطاء شائعة: افتراض الفعالية من وجود التوقيع؛ اختبار ضابط شهري بعينة يومية؛ اعتبار انحرافًا واحدًا فشلًا كاملًا؛ وتوصية «التدريب» بدلًا من إصلاح التصميم.'},
]

s6 = [
 {'type':'p','t':'الضوابط تقلل المخاطر بأنواعها المختلفة، وتُقيَّم على ثلاثة أبعاد: التصميم والفعالية والكفاءة. إطار COSO يقدم المكونات الخمسة، والاختبار يتبع تكرار الضابط، والتوصية الجيدة تغيّر التصميم لا السلوك فقط.'},
 {'type':'ul','items':[
   'الضابط الوقائي يمنع، والكاشف يكتشف، والتصحيحي يعالج.',
   'المكونات الخمسة تُحفظ وتُطبَّق على أي عملية.',
   'التصميم والفعالية والكفاءة ثلاثة أسئلة مختلفة.',
   'حجم العينة يتبع التكرار.',
   'التوصية تعالج السبب الجذري.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل الضابط يعالج الخطر بطبيعته؟','سؤال تصميم'],
   ['هل عمل في الفترة؟','سؤال فعالية يحتاج دليلًا'],
   ['هل تكلفته أقل من الخطر؟','سؤال كفاءة'],
   ['ما حجم العينة؟','حسب تكرار الضابط'],
   ['ماذا لو وجدت انحرافات؟','توسيع العينة وتحديد السبب والنمط'],
   ['ما التوصية المناسبة؟','إصلاح التصميم: آلي، فصل مهام، رقابة كاشفة']]},
]

ar['mcq'] = [
 {'q':'ما الفرق بين تصميم الضابط وفعاليته التشغيلية؟',
  'opts':['لا فرق، الاثنان يعنيان وجود الضابط',
          'التصميم: هل يعالج الخطر بطبيعته؛ الفعالية: هل عمل كما صُمم في الفترة',
          'التصميم يخص الضوابط الآلية والفعالية تخص اليدوية',
          'الفعالية تُفترض من وجود التوقيع'],
  'a':1,
  'why':'التصميم حكم على ملاءمة الضابط للخطر، والفعالية حكم على تشغيله فعليًا، ويحتاج كل منهما دليلًا مختلفًا.'},
 {'q':'مطابقة بنكية شهرية تُعد من أي نوع من الضوابط؟',
  'opts':['وقائي','كاشف','تصحيحي','توجيهي'],
  'a':1,
  'why':'المطابقة تكشف الفروق بعد حدوثها، فهي ضابط كاشف. الوقائي يمنع، والتصحيحي يعالج الأثر بعد الاكتشاف.'},
 {'q':'أي مما يلي ليس من مكونات إطار COSO الخمسة؟',
  'opts':['بيئة الرقابة','تقييم المخاطر','أنشطة الرقابة','تقييم أداء الموظفين'],
  'a':3,
  'why':'المكونات الخمسة: بيئة الرقابة، تقييم المخاطر، أنشطة الرقابة، المعلومات والتواصل، أنشطة المتابعة. تقييم أداء الموظفين جزء من إدارة الموارد البشرية لا مكونًا مستقلًا.'},
 {'q':'ضابط يعمل مرة شهريًا. ما حجم العينة الأنسب للاختبار؟',
  'opts':['١','٢ إلى ٤','١٥ إلى ٢٥','٦٠'],
  'a':1,
  'why':'العينة تتبع تكرار الضابط: الشهري (١٢ حالة سنويًا) يُختبر بعينة صغيرة من ٢ إلى ٤، بينما اليومي يحتاج ١٥ إلى ٢٥.'},
 {'q':'وجد المراجع ٤ حالات تجاوز في ضابط اعتماد من ٤٠ حالة. ما الإجراء الأنسب؟',
  'opts':['اعتبار الضابط فعّالًا لأن النسبة صغيرة',
          'توسيع العينة وفهم السبب والنمط ثم تقييم أثر الانحراف',
          'إغلاق النتيجة بلا توصية',
          'توصية بتدريب الموظفين فقط'],
  'a':1,
  'why':'الانحراف يحتاج توسيعًا وتحليلًا للسبب والنمط قبل الحكم، ولا يُحكم بالتصغير أو بالافتراض. التوصية لاحقًا تعالج السبب.'},
 {'q':'أي توصية تعالج سبب تجاوز الاعتماد المزدوج؟',
  'opts':['توعية الموظفين بأهمية الاعتماد',
          'منع النظام إصدار الأمر بلا اعتماد ثانٍ فوق الحد مع تقرير استثناءات',
          'زيادة عدد الموظفين في المشتريات',
          'تقليل حد الاعتماد إلى ١٠ آلاف'],
  'a':1,
  'why':'الضابط الآلي يمنع التجاوز من المصدر، والتقرير الكاشف يكشف المحاولات. التوعية لا تغيّر التصميم.'},
 {'q':'ما المقصود بكفاءة الضابط؟',
  'opts':['سرعة تنفيذه',
          'أن تكون تكلفته أقل من الخطر الذي يخفضه',
          'أن ينفّذه موظف مؤهل',
          'أن يكون آليًا'],
  'a':1,
  'why':'الكفاءة علاقة تكلفة بمنفعة: هل تكلفة تشغيل الضابط أقل من الخسارة المتوقعة التي يمنعها؟'},
 {'q':'من المسؤول عن تصميم الضوابط الداخلية؟',
  'opts':['المراجعة الداخلية','الإدارة التنفيذية','المدقق الخارجي','لجنة المراجعة'],
  'a':1,
  'why':'الإدارة تصمم وتشغّل الضوابط، والمراجعة الداخلية تقيّمها، والمدقق الخارجي يعطي رأيًا في القوائم، ولجنة المراجعة تشرف.'},
]

en = {}
en['title'] = 'Internal controls: types, design and effectiveness'
en['sub'] = ('Part 1 · Section C — the purpose of controls, their types (preventive, detective, corrective, directive; '
             'manual and automated), the COSO framework and its five components, the difference between design, '
             'operating effectiveness and efficiency, and how an auditor tests a control and judges it.')

en['tree'] = [
 {'t': 'Purpose of controls', 'kids': [
   'Reduce risk to an acceptable level',
   'Protect assets and information accuracy',
   'Achieve compliance with policy and law',
   'Support operational objectives']},
 {'t': 'Control types', 'kids': [
   'Preventive: stop the error before it happens',
   'Detective: find it afterwards',
   'Corrective: fix the effect',
   'Directive: guide behaviour (policy, training)',
   'Manual versus automated']},
 {'t': 'The COSO framework', 'kids': [
   'Control environment',
   'Risk assessment',
   'Control activities',
   'Information and communication',
   'Monitoring activities']},
 {'t': 'Design, effectiveness, efficiency', 'kids': [
   'Design: does the control address the risk by nature?',
   'Operating effectiveness: does it work as designed?',
   'Efficiency: is the cost below the benefit?']},
 {'t': 'Testing controls', 'kids': [
   'Understand design through enquiry and documents',
   'Walkthrough',
   'Sample testing or reperformance',
   'Evaluate exceptions and their effect']},
]

en_s1 = [
 {'type':'p','t':'An internal control is not a signature on a form; it is a procedure that lowers the likelihood or impact of error. When an auditor says a control is effective, three things are being said: it is designed to address the risk, it operated as designed during the period, and its cost is reasonable against the risk it reduces.'},
 {'type':'p','t':'The most common error is confusing the existence of a control with its effectiveness: a manager’s signature on a purchase order is a preventive control, but it does not mean the manager actually reviews before signing. Effectiveness is tested, never assumed from the existence of a procedure.'},
 {'type':'note','t':'Rule: design answers “does this control address the risk?”, effectiveness answers “did it work in all or most cases?”, and efficiency answers “is its cost below the risk it prevents?”'},
]

en_s2 = [
 {'type':'h','t':'1) Purpose and types of controls'},
 {'type':'table','title':'Control type, examples and limits',
  'head':['Type','Examples','Limits'],
  'rows':[
   ['Preventive','Segregation of duties, approval limits, verification before payment','Does not detect what bypassed it, and can be overridden by exceptions'],
   ['Detective','Bank reconciliations, exception reports, supervisory review','Detects after the event and needs follow-up'],
   ['Corrective','Correcting an error, recovering a payment, adjusting a balance','Treats the effect, not the cause'],
   ['Directive','Policies, training, work instructions','Depends on compliance and does not execute itself'],
   ['Manual','Employee review, signature','Prone to human error and override'],
   ['Automated','System validation, automatic matching, access controls','Depends on configuration integrity and data quality']]},
 {'type':'h','t':'2) COSO: the five components'},
 {'type':'ol','items':[
   'Control environment: integrity, competence, structure, authority and responsibility.',
   'Risk assessment: identifying and analysing risks against objectives.',
   'Control activities: the procedures that reduce risk (segregation, approvals, reconciliations).',
   'Information and communication: reliable internal and external information flow.',
   'Monitoring activities: ongoing or separate evaluations of control effectiveness.']},
 {'type':'p','t':'An exam note: internal audit assesses the five components, it does not create them. Writing a segregation-of-duties policy is management’s job; assessing it is the auditor’s.'},
 {'type':'h','t':'3) Design, operating effectiveness and efficiency'},
 {'type':'table','title':'The three questions',
  'head':['Dimension','Question','Evidence'],
  'rows':[
   ['Design','Does the control address the risk by nature?','Risk analysis, process map, discussion with the owner'],
   ['Operating effectiveness','Did it operate as designed during the period?','Sample, reperformance, direct observation'],
   ['Efficiency','Is the cost below the risk it reduces?','Operating cost against expected loss']]},
 {'type':'h','t':'4) How a control is tested'},
 {'type':'ul','items':[
   'Understand design: who performs it, when, what evidence it produces and who reviews it.',
   'Walkthrough: follow one transaction end to end.',
   'Test effectiveness: a sample sized to the control’s frequency (daily, monthly, per transaction).',
   'Reperform: execute the control again and compare the result.',
   'Evaluate exceptions: are they isolated or a pattern, and what is the effect?']},
]

en_s3 = [
 {'type':'p','t':'Questions describe a control and ask whether the design is adequate and whether effectiveness is demonstrated. The answer depends on the nature of the risk and the frequency. A monthly control is not tested with a sample of daily transactions, and an automated control is tested by inspecting configuration and exceptions.'},
 {'type':'table','title':'Indicative sample size by control frequency',
  'head':['Frequency','Population a year','Indicative sample'],
  'rows':[
   ['Annual','1','1'],
   ['Quarterly','4','2'],
   ['Monthly','12','2 to 4'],
   ['Weekly','52','5 to 9'],
   ['Daily','250','15 to 25'],
   ['Per transaction','Thousands','25 to 60 with statistical evaluation']]},
 {'type':'p','t':'One exception in a daily control is not automatically a failure, but it requires expanding the sample and understanding the cause. Two or three exceptions in a small sample point to a design or operating pattern of failure.'},
]

en_s4 = [
 {'type':'p','t':'A distribution company: purchase orders above SAR 50,000 require both the procurement manager’s and the finance manager’s approval. Testing found four orders totalling SAR 180,000 signed by one manager only, five cases with no quotations attached, and monthly bank reconciliations late by 15 days in seven of twelve months.'},
 {'type':'table','title':'Control, result, conclusion',
  'head':['Control','Result','Conclusion'],
  'rows':[
   ['Dual approval above SAR 50,000','4 of 40 cases had no second approval (10%)','Material exception: operating effectiveness failure'],
   ['Quotations attached','5 of 40 with no quotations (12.5%)','Competition control failure'],
   ['Monthly bank reconciliation','7 of 12 late','Weak timeliness that reduces the detective value']]},
 {'type':'calc','title':'The effect of the exceptions in numbers',
  'lines':[
   ['Sample size','40 purchase orders'],
   ['Total value of the sample','SAR 4,800,000'],
   ['Cases without the second approval','4 cases'],
   ['Value of the unapproved cases','SAR 720,000'],
   ['Exception rate by value','15%'],
   ['Projected exceptions on the population (240 orders)','24 orders at about SAR 4.3 million'],
   ['Decision','A high-risk finding reported to the audit committee, with an automated control recommended']]},
 {'type':'p','t':'The right recommendation is not “remind staff”, but an automated control: the system blocks a purchase order above SAR 50,000 without the second approval, with a monthly exception report reviewed by an independent supervisor. The automated control prevents the override; the report detects attempts.'},
 {'type':'note','t':'Notice the difference between a weak recommendation (awareness) and a strong one (automated control plus detective oversight). CIA questions prefer the action that changes design over the one that lectures people.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Controls reduce risk to an acceptable level; they do not eliminate it.',
   'Types: preventive, detective, corrective, directive; manual and automated.',
   'COSO: control environment, risk assessment, control activities, information and communication, monitoring.',
   'Design addresses the risk, effectiveness is tested, efficiency compares cost and benefit.',
   'Sample size follows control frequency, not company size.',
   'One exception requires expansion; a pattern is a finding.',
   'A good recommendation changes design (automation or segregation), not just awareness.']},
 {'type':'note','t':'Common mistakes: assuming effectiveness from a signature; testing a monthly control with a daily sample; treating one exception as a total failure; and recommending training instead of fixing design.'},
]

en_s6 = [
 {'type':'p','t':'Controls reduce risk across all its types and are judged on three dimensions: design, effectiveness and efficiency. The COSO framework supplies the five components, testing follows frequency, and a good recommendation changes the design rather than only the behaviour.'},
 {'type':'ul','items':[
   'Preventive controls stop, detective controls find, corrective controls fix.',
   'The five COSO components are memorised and applied to any process.',
   'Design, effectiveness and efficiency are three different questions.',
   'Sample size follows frequency.',
   'Recommendations address root cause.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Does the control address the risk by nature?','A design question'],
   ['Did it operate during the period?','An effectiveness question needing evidence'],
   ['Is its cost below the risk?','An efficiency question'],
   ['What sample size?','By control frequency'],
   ['What if exceptions are found?','Expand the sample and determine cause and pattern'],
   ['What recommendation?','Fix the design: automate, segregate, add detective oversight']]},
]

en['mcq'] = [
 {'q':'What is the difference between control design and operating effectiveness?',
  'opts':['There is none; both mean the control exists',
          'Design asks whether the control addresses the risk; effectiveness asks whether it operated as designed',
          'Design applies to automated controls and effectiveness to manual ones',
          'Effectiveness is assumed from the existence of a signature'],
  'a':1,
  'why':'Design judges whether the control fits the risk; effectiveness judges actual operation. Each needs different evidence.'},
 {'q':'A monthly bank reconciliation is which type of control?',
  'opts':['Preventive','Detective','Corrective','Directive'],
  'a':1,
  'why':'Reconciliation detects differences after they occur, making it detective. Preventive stops, corrective fixes the effect after detection.'},
 {'q':'Which is NOT one of the five COSO components?',
  'opts':['Control environment','Risk assessment','Control activities','Employee performance appraisal'],
  'a':3,
  'why':'The five are control environment, risk assessment, control activities, information and communication, and monitoring. Performance appraisal belongs to human resource management.'},
 {'q':'A control operates monthly. What sample size is most appropriate?',
  'opts':['1','2 to 4','15 to 25','60'],
  'a':1,
  'why':'Sample size follows frequency: a monthly control (12 instances) needs 2 to 4, while a daily control needs 15 to 25.'},
 {'q':'An auditor finds 4 exceptions in 40 approval cases. What is the most appropriate action?',
  'opts':['Conclude the control is effective because the rate is low',
          'Expand the sample, understand the cause and pattern, and assess the effect',
          'Close the finding without a recommendation',
          'Recommend training only'],
  'a':1,
  'why':'Exceptions require expansion and analysis of cause and pattern before judgement. Neither minimising nor assuming is acceptable; the recommendation follows the analysis.'},
 {'q':'Which recommendation addresses the cause of bypassed dual approval?',
  'opts':['Awareness training on the importance of approval',
          'System blocks orders above the limit without the second approval, with an exception report',
          'Hiring more procurement staff',
          'Lowering the approval threshold to SAR 10,000'],
  'a':1,
  'why':'An automated control prevents the bypass at source and an exception report detects attempts. Awareness does not change design.'},
 {'q':'What does control efficiency mean?',
  'opts':['How fast it is performed',
          'That its cost is below the risk it reduces',
          'That a qualified person performs it',
          'That it is automated'],
  'a':1,
  'why':'Efficiency is a cost-benefit relationship: is the cost of operating the control lower than the expected loss it prevents?'},
 {'q':'Who is responsible for designing internal controls?',
  'opts':['Internal audit','Executive management','The external auditor','The audit committee'],
  'a':1,
  'why':'Management designs and operates controls, internal audit assesses them, the external auditor opines on the financial statements and the audit committee oversees.'},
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

d = {'slug':'c1-08','crumb_ar':'الجزء الأول · القسم ج · الموضوع ٨','crumb_en':'Part 1 · Section C · Topic 8',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-08.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
