# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'برنامج العمل والإجراءات والموارد'
ar['sub'] = ('الجزء الثاني · القسم أ — كيف يُبنى برنامج عمل يختبر التصميم والفعالية والكفاءة، '
             'أساليب الاختبار في المحاسبة والمالية والتقنية والعمليات والأمن السيبراني، '
             'وتحديد الموارد المالية والبشرية والتقنية وأثر محدوديتها (المعايير 13.5 و13.6).')

ar['tree'] = [
 {'t': 'برنامج العمل', 'kids': [
   'خطوات مرتبطة بالمخاطر والأهداف',
   'إجراء لكل خطوة ودليل متوقع',
   'من ينفّذ ومتى',
   'قابل للتعديل عند التغيير']},
 {'t': 'أنواع الإجراءات', 'kids': [
   'اختبار التصميم',
   'اختبار الفعالية',
   'اختبار الكفاءة',
   'إجراءات تحليلية',
   'استقصاء وملاحظة وسير إجرائي']},
 {'t': 'أساليب الاختبار حسب المجال', 'kids': [
   'المحاسبة والمالية: عينة، مطابقة، إعادة حساب',
   'التقنية: صلاحيات، إعدادات، سجلات',
   'العمليات: ملاحظة، سير إجرائي، قياس زمن',
   'الأمن السيبراني: فحص ضوابط ومراجعة حوادث']},
 {'t': 'الموارد', 'kids': [
   'مالية: ميزانية وساعات',
   'بشرية: عدد ومهارات وتوفر',
   'تقنية: أدوات تحليل ووصول للبيانات',
   'خارجية: خبراء وخدمات مشتركة']},
 {'t': 'محدودية الموارد', 'kids': [
   'توثيق الأثر على النطاق',
   'إبلاغ صاحب القرار',
   'بدائل: أتمتة، عينات أذكى، خدمات مشتركة',
   'عدم تقليص صامت']},
]

s1 = [
 {'type':'p','t':'برنامج العمل هو ترجمة التقييم إلى خطوات: لكل مخاطرة، إجراء محدد، ودليل متوقع، ومن ينفّذه. البرنامج ليس قائمة أنشطة عامة مثل «مراجعة المشتريات»، بل «اختبار ٤٠ أمر شراء فوق الحد للتحقق من الاعتماد المزدوج، ومقارنة ١٥ سعرًا بعروض سوقية، وفحص صلاحيات مستخدمي المشتريات».'},
 {'type':'p','t':'البرنامج الجيد يذكر أيضًا نوع الاختبار: هل نختبر التصميم (هل الضابط يعالج الخطر بطبيعته؟)، أم الفعالية (هل عمل فعلًا؟)، أم الكفاءة (هل تكلفته أقل من الخطر؟). الخلط بين الأنواع يجعل التقرير يقول «الضابط فعّال» بناءً على قراءة إجراء مكتوب فقط.'},
 {'type':'note','t':'قاعدة: كل بند في البرنامج يجب أن يُجيب على: أي خطر يعالج؟ ما الدليل المطلوب؟ كيف سيُحصل عليه؟ وما معيار الحكم؟'},
]

s2 = [
 {'type':'h','t':'١) بناء برنامج العمل'},
 {'type':'ol','items':[
   'خذ المخاطر المرتبة من التقييم التفصيلي.',
   'حدد لكل مخاطرة الضابط أو الضوابط المقابلة.',
   'اختر الإجراء المناسب: فحص مستندات، إعادة تنفيذ، تحليل بيانات، ملاحظة، استقصاء.',
   'حدد حجم العينة أو نطاق التحليل بناءً على تكرار الضابط وحجم المجتمع.',
   'حدد الدليل المتوقع ومعيار الحكم.',
   'حدد من ينفّذ والوقت التقديري.',
   'راجع البرنامج مع المشرف قبل البدء.']},
 {'type':'h','t':'٢) أنواع الإجراءات ومتى تُستخدم'},
 {'type':'table','title':'الإجراء، ما يثبته، وحدوده',
  'head':['الإجراء','ما يثبته','حدوده'],
  'rows':[
   ['فحص مستندات','وجود الضابط وأثره','لا يثبت أنه نُفّذ بعناية'],
   ['إعادة تنفيذ','أن الضابط يعمل عند تطبيقه','لا يثبت التطبيق المستمر'],
   ['تحليل بيانات كامل','أنماط وانحرافات على مستوى المجتمع','يعتمد على جودة البيانات'],
   ['ملاحظة مباشرة','السلوك الفعلي في وقت معين','تأثير الملاحظة على السلوك'],
   ['سير إجرائي','فهم التدفق ونقاط الخطر','حالة واحدة لا تمثل الكل'],
   ['استقصاء','فهم وتفسير','يعتمد على صدق المستجيب']]},
 {'type':'h','t':'٣) أساليب الاختبار حسب المجال'},
 {'type':'table','title':'المجال والأسلوب المناسب',
  'head':['المجال','أسلوب مناسب','مثال'],
  'rows':[
   ['المحاسبة والمالية','عينة، مطابقة، إعادة حساب','مطابقة ٤٠ فاتورة بأوامر الشراء والاستلام'],
   ['التقنية','فحص إعدادات وصلاحيات وسجلات','تقرير صلاحيات مستخدمي المشتريات وسجل التغييرات'],
   ['العمليات','ملاحظة وسير إجرائي وقياس','تتبع عملية استلام من البوابة للمستودع'],
   ['الأمن السيبراني','فحص ضوابط ومراجعة حوادث','مراجعة آخر ١٠ حوادث واستجابتها'],
   ['الموارد البشرية','مطابقة ملفات واعتمادات','مطابقة الموظفين بسجلات الرواتب']]},
 {'type':'p','t':'الاختبار الجيد يخلط بين أسلوبين على الأقل حين تكون المخاطرة عالية: تحليل بيانات يكشف النمط، وفحص مستندات يؤكد الحالة. الاعتماد على أسلوب واحد يجعل النتيجة عرضة للطعن من جهة واحدة فقط.'},
 {'type':'h','t':'٤) تحديد الموارد'},
 {'type':'p','t':'الموارد ثلاثة أنواع: مالية (ميزانية المهمة وساعاتها)، وبشرية (عدد المراجعين ومهاراتهم وتوفرهم في التوقيت)، وتقنية (أدوات التحليل والوصول إلى البيانات وأنظمة الاستعلام). وتضاف إليها الموارد الخارجية: خبير تقني، أو مقدم خدمة مشتركة، أو مستشار قانوني عند الحاجة.'},
 {'type':'p','t':'تقدير الموارد يبدأ من البرنامج لا من العكس: احسب ساعات كل إجراء ثم اجمعها، وأضف وقت الإشراف والمراجعة والتقرير. البرنامج الذي يُبنى على «ما هو متاح» يتحول إلى تغطية ناقصة معلنة أو غير معلنة.'},
 {'type':'h','t':'٥) محدودية الموارد وكيف تُدار'},
 {'type':'ul','items':[
   'حدد الأثر على النطاق بدقة: أي مخاطر لن تُغطى أو ستُغطى بتعمق أقل.',
   'قدّم الأثر بالأرقام: ساعات، عدد مهام، نسبة تغطية.',
   'اعرض البدائل: أتمتة الاختبار، عينات أذكى، خدمات مشتركة، تأجيل مهام أقل خطرًا.',
   'احصل على قرار موثق من صاحب السلطة (المدير التنفيذي أو المجلس).',
   'وثّق القرار في ملف المهمة، ليكون مرجعًا عند أي سؤال لاحق.']},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُعطى برنامج عمل ناقص ويُطلب استكماله أو تقييمه. ابحث عن ثلاثة عيوب متكررة: بند بلا دليل متوقع، بند بلا معيار حكم، وبند يعتمد على أسلوب واحد لمخاطرة عالية. ثم اقترح الإضافة المحددة لا العامة.'},
 {'type':'table','title':'عيب في البرنامج والتصحيح',
  'head':['العيب','التصحيح'],
  'rows':[
   ['«مراجعة ضوابط المشتريات»','تحديد الإجراء: اختبار ٤٠ أمرًا + فحص صلاحيات + مقارنة أسعار'],
   ['«التأكد من الالتزام»','تحديد المعيار والسياسة والفترة'],
   ['«مقابلة المدير» فقط','إضافة فحص مستندات وتحليل بيانات'],
   ['«عينة ٥ حالات» لمخاطرة عالية','توسيع العينة أو تحليل المجتمع كاملًا'],
   ['«لا يوجد وقت للاختبار»','توثيق الأثر وطلب قرار أو تقليص معلن']]},
]

s4 = [
 {'type':'p','t':'مهمة مراجعة دورة الشراء إلى الدفع: المخاطرة الأعلى هي تجاوز الاعتماد. البرنامج المقترح من الفريق: «مراجعة ١٠ أوامر شراء ومقابلة مدير المشتريات». ميزانية المهمة ١٢٠ ساعة، والفريق مراجعان أحدهما جديد، ونظام المشتريات لا يسمح باستخراج تقرير صلاحيات جاهز.'},
 {'type':'table','title':'البرنامج المقترح وتقييمه',
  'head':['البند','التقييم','التصحيح'],
  'rows':[
   ['١٠ أوامر شراء','عينة صغيرة لمخاطرة عالية','تحليل كل الأوامر فوق الحد + عينة ٤٠'],
   ['مقابلة المدير','أسلوب واحد','إضافة فحص مستندات وسجل تغييرات'],
   ['لا فحص صلاحيات','فجوة في المخاطرة الأعلى','استخراج تقرير الصلاحيات من النظام'],
   ['مراجع جديد بلا إشراف','فجوة كفاءة','إشراف مباشر ومراجعة عمل']]},
 {'type':'calc','title':'توزيع الساعات بعد التصحيح',
  'lines':[
   ['تحليل كل الأوامر فوق الحد (٢٤٠ أمرًا)','٢٤ ساعة'],
   ['عينة ٤٠ أمرًا لفحص المستندات','٢٠ ساعة'],
   ['فحص الصلاحيات وسجل التغييرات','١٢ ساعة'],
   ['مقابلات وسير إجرائي','١٠ ساعات'],
   ['مراجعة إشرافية وتقرير','١٨ ساعة'],
   ['الإجمالي','٨٤ ساعة'],
   ['الميزانية المتاحة','١٢٠ ساعة'],
   ['الفارق المتاح','٣٦ ساعة (يمكن توسيع عينة الأسعار)']]},
 {'type':'note','t':'لاحظ أن التصحيح لم يستنفد الميزانية؛ البرنامج السيئ لم يكن أرخص، بل كان أقل تغطية بنفس التكلفة تقريبًا.'},
]

s5 = [
 {'type':'ul','items':[
   'البرنامج يترجم المخاطر إلى إجراءات وأدلة ومعايير.',
   'ثلاثة أنواع اختبار: تصميم، فعالية، كفاءة.',
   'أساليب: مستندات، إعادة تنفيذ، تحليل بيانات، ملاحظة، سير إجرائي، استقصاء.',
   'المخاطرة العالية تحتاج أسلوبين على الأقل.',
   'الموارد: مالية وبشرية وتقنية وخارجية.',
   'محدودية الموارد تُوثّق وتُبلَّغ وتُدار ببدائل.',
   'لا تقليص صامت للنطاق.']},
 {'type':'note','t':'أخطاء شائعة: برنامج عام بلا إجراءات محددة؛ عينة صغيرة لمخاطرة عالية؛ الاعتماد على المقابلة وحدها؛ وعدم مراجعة البرنامج إشرافيًا قبل البدء.'},
]

s6 = [
 {'type':'p','t':'برنامج العمل يحوّل التقييم إلى خطوات قابلة للتنفيذ، ولكل خطوة إجراء ودليل ومعيار ومنفّذ ووقت. ويُختار الأسلوب حسب المجال والمخاطرة، وتُقدَّر الموارد من البرنامج لا قبله، وتُدار محدوديتها بقرار موثق.'},
 {'type':'ul','items':[
   'كل بند برنامج مرتبط بمخاطرة.',
   'الدليل المتوقع يُحدد مسبقًا.',
   'الأسلوب يتبع طبيعة المخاطرة.',
   'الموارد تُحسب من البرنامج.',
   'المحدودية تُعلن لا تُخفى.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف يُبنى البرنامج؟','من المخاطر المرتبة إلى إجراء ودليل ومعيار'],
   ['ما نوع الاختبار المطلوب؟','تصميم أو فعالية أو كفاءة بحسب الهدف'],
   ['ما الأسلوب المناسب؟','حسب المجال والمخاطرة، وأسلوبان للمخاطرة العالية'],
   ['كيف تُقدَّر الموارد؟','من ساعات البرنامج + إشراف وتقرير'],
   ['ماذا لو نقصت الموارد؟','توثيق الأثر وبدائل وقرار موثق']]},
]

ar['mcq'] = [
 {'q':'ما الذي يجب أن يتضمنه كل بند في برنامج العمل؟',
  'opts':['اسم المنفّذ فقط',
          'الخطر والإجراء والدليل المتوقع ومعيار الحكم',
          'تقدير التكلفة فقط',
          'اسم الإدارة المسؤولة'],
  'a':1,
  'why':'البند الجيد يربط الخطر بإجراء محدد ودليل متوقع ومعيار حكم، وإلا تحول البرنامج إلى قائمة أنشطة بلا معنى.'},
 {'q':'فحص إعدادات النظام وصلاحيات المستخدمين يثبت أساسًا:',
  'opts':['فعالية الضوابط التشغيلية على مدار السنة',
          'تصميم الضابط الآلي ووجود المنع',
          'كفاءة الضابط',
          'التزام الموظفين بالسياسة'],
  'a':1,
  'why':'فحص الإعدادات يثبت التصميم ووجود المنع. الفعالية التشغيلية تحتاج اختبار حالات وسجلات على مدار الفترة.'},
 {'q':'مخاطرة عالية تعتمد على «مقابلة المدير» فقط. ما التصحيح؟',
  'opts':['تكرار المقابلة',
          'إضافة فحص مستندات وتحليل بيانات لتأكيد ما قيل',
          'الاكتفاء برأي المدير',
          'تأجيل المهمة'],
  'a':1,
  'why':'المقابلة تفهم وتفسر ولا تثبت. المخاطرة العالية تحتاج تأكيدًا مستقلاً عبر مستندات أو تحليل.'},
 {'q':'من أين تُقدَّر موارد المهمة؟',
  'opts':['من الميزانية المتاحة أولًا',
          'من ساعات إجراءات البرنامج مضافًا إليها الإشراف والتقرير',
          'من عدد المراجعين المتاحين فقط',
          'من ميزانية العام السابق'],
  'a':1,
  'why':'التقدير يبدأ من البرنامج ثم يُقارن بالموارد المتاحة. البدء من المتاح ينتج تغطية ناقصة مقنّعة.'},
 {'q':'ما البديل الأنسب عند نقص الساعات لمهمة عالية المخاطر؟',
  'opts':['تقليص العينة بصمت',
          'أتمتة الاختبار أو تحليل المجتمع كاملًا بأدوات بيانات',
          'تأجيل المهمة سنة',
          'الاعتماد على عمل الإدارة'],
  'a':1,
  'why':'الأتمتة وتحليل المجتمع يزيدان التغطية بنفس الساعات. التقليص الصامت يخالف العناية الواجبة.'},
 {'q':'ما الذي يميز اختبار الكفاءة عن اختبار الفعالية؟',
  'opts':['لا فرق',
          'الكفاءة تقارن تكلفة الضابط بالخطر الذي يخفضه',
          'الكفاءة تخص الضوابط الآلية فقط',
          'الفعالية تقاس بالتكلفة'],
  'a':1,
  'why':'الفعالية تجيب: هل يعمل الضابط؟ والكفاءة تجيب: هل تكلفته أقل من الخطر الذي يمنعه؟'},
 {'q':'لماذا يُراجع المشرف برنامج العمل قبل البدء؟',
  'opts':['للموافقة الشكلية',
          'للتأكد من تغطية المخاطر وملاءمة الإجراءات والأدلة',
          'لتقليل ساعات الفريق',
          'لإرضاء الإدارة'],
  'a':1,
  'why':'المراجعة الإشرافية المبكرة تكشف الفجوات قبل استهلاك الوقت، وتضمن أن البرنامج يعالج المخاطر الأعلى لا الأسهل.'},
 {'q':'ما أثر محدودية الموارد على النطاق؟',
  'opts':['لا أثر إذا كان الفريق خبيرًا',
          'تُقلَّص التغطية ويجب توثيق الأثر وإبلاغ صاحب القرار',
          'تُلغى المهمة تلقائيًا',
          'تُزاد العينة تعويضًا'],
  'a':1,
  'why':'نقص الموارد يقلّص التغطية، وهذا يجب أن يُوثَّق ويُبلَّغ ليقرر صاحب السلطة: موارد إضافية أو قبول رسمي أو تعديل الخطة.'},
]

en = {}
en['title'] = 'The engagement work program, procedures and resources'
en['sub'] = ('Part 2 · Section A — building a work programme that tests design, effectiveness and efficiency, testing '
             'methods across accounting, finance, technology, operations and cyber security, and determining financial, '
             'human and technology resources and the effect of their limits (Standards 13.5 and 13.6).')

en['tree'] = [
 {'t': 'The work programme', 'kids': [
   'Steps tied to risks and objectives',
   'A procedure per step with expected evidence',
   'Who performs it and when',
   'Adjustable when things change']},
 {'t': 'Types of procedures', 'kids': [
   'Design testing',
   'Operating effectiveness testing',
   'Efficiency testing',
   'Analytical procedures',
   'Enquiry, observation and walkthrough']},
 {'t': 'Methods by domain', 'kids': [
   'Accounting and finance: sampling, matching, recomputation',
   'Technology: access, configuration, logs',
   'Operations: observation, walkthrough, timing',
   'Cyber: control review and incident review']},
 {'t': 'Resources', 'kids': [
   'Financial: budget and hours',
   'Human: numbers, skills and availability',
   'Technology: analytics tools and data access',
   'External: experts and co-sourcing']},
 {'t': 'Resource limitations', 'kids': [
   'Document the effect on scope',
   'Report to the decision owner',
   'Alternatives: automation, smarter sampling, co-sourcing',
   'No silent reduction']},
]

en_s1 = [
 {'type':'p','t':'The work programme translates the assessment into steps: for each risk, a specific procedure, the expected evidence, and who performs it. It is not a list of general activities such as “review procurement”, but “test 40 purchase orders above the limit for dual approval, compare 15 prices with market quotes, and examine procurement user access”.'},
 {'type':'p','t':'A good programme also states the type of test: design (does the control address the risk by nature?), operating effectiveness (did it work?), or efficiency (is its cost below the risk?). Mixing them produces a report saying “the control is effective” based only on reading a written procedure.'},
 {'type':'note','t':'Rule: every programme item answers: which risk does it address, what evidence is required, how will it be obtained, and what is the criterion for judgement?'},
]

en_s2 = [
 {'type':'h','t':'1) Building the work programme'},
 {'type':'ol','items':[
   'Take the prioritised risks from the detailed assessment.',
   'Identify the matching control or controls for each risk.',
   'Choose the procedure: document inspection, reperformance, data analysis, observation, enquiry.',
   'Set the sample size or analysis scope from control frequency and population size.',
   'Define the expected evidence and the criterion.',
   'Assign who performs it and the estimated time.',
   'Have the programme reviewed by the supervisor before starting.']},
 {'type':'h','t':'2) Procedure types and when they are used'},
 {'type':'table','title':'Procedure, what it proves, its limits',
  'head':['Procedure','What it proves','Limits'],
  'rows':[
   ['Document inspection','The control exists and leaves a trace','Does not prove it was performed with care'],
   ['Reperformance','The control works when applied','Does not prove consistent application'],
   ['Full-population analysis','Patterns and exceptions across the population','Depends on data quality'],
   ['Direct observation','Actual behaviour at a point in time','Observation affects behaviour'],
   ['Walkthrough','Understanding of flow and risk points','One case does not represent all'],
   ['Enquiry','Understanding and explanation','Depends on the respondent’s candour']]},
 {'type':'h','t':'3) Testing methods by domain'},
 {'type':'table','title':'Domain and suitable method',
  'head':['Domain','Suitable method','Example'],
  'rows':[
   ['Accounting and finance','Sampling, matching, recomputation','Match 40 invoices to orders and receipts'],
   ['Technology','Configuration, access and log review','Procurement user access report and change log'],
   ['Operations','Observation, walkthrough, timing','Follow one receipt from gate to warehouse'],
   ['Cyber security','Control review and incident review','Review the last 10 incidents and responses'],
   ['Human resources','File and approval matching','Match employees to payroll records']]},
 {'type':'p','t':'Good testing combines at least two methods where risk is high: analytics that reveals the pattern and document inspection that confirms the case. Relying on one method leaves the conclusion exposed to a single line of challenge.'},
 {'type':'h','t':'4) Determining resources'},
 {'type':'p','t':'Resources are of three kinds: financial (budget and hours), human (numbers, skills and availability at the right time) and technological (analytics tools, data access, query systems). External resources sit alongside them: a technical expert, a co-sourcing provider, or legal counsel where needed.'},
 {'type':'p','t':'Resource estimation starts from the programme, not the reverse: calculate the hours for each procedure, add supervision, review and reporting time. A programme built on “what is available” becomes either a declared or a concealed coverage gap.'},
 {'type':'h','t':'5) Managing resource limitations'},
 {'type':'ul','items':[
   'Define the effect on scope precisely: which risks will not be covered or covered less deeply.',
   'Present the effect in numbers: hours, engagements, coverage percentage.',
   'Offer alternatives: automate testing, smarter sampling, co-sourcing, defer lower-risk work.',
   'Obtain a documented decision from the authority (the CAE or the board).',
   'Record the decision in the engagement file as the reference for any later question.']},
]

en_s3 = [
 {'type':'p','t':'Questions give an incomplete programme and ask to complete or assess it. Look for three recurring defects: an item with no expected evidence, an item with no criterion, and an item relying on a single method for a high risk. Then propose the specific addition, not a general one.'},
 {'type':'table','title':'Programme defect and the fix',
  'head':['Defect','Fix'],
  'rows':[
   ['“Review procurement controls”','Specify: test 40 orders + access review + price comparison'],
   ['“Confirm compliance”','Define the criterion, policy and period'],
   ['“Interview the manager” only','Add document inspection and data analysis'],
   ['“A sample of 5” for a high risk','Widen the sample or analyse the full population'],
   ['“There is no time to test”','Document the effect and obtain a decision or disclose the reduction']]},
]

en_s4 = [
 {'type':'p','t':'A procure-to-pay engagement: the highest risk is approval override. The team’s proposed programme is “review 10 purchase orders and interview the procurement manager”. The engagement budget is 120 hours, the team has two auditors one of whom is new, and the procurement system cannot produce a ready access report.'},
 {'type':'table','title':'The proposed programme and its assessment',
  'head':['Item','Assessment','Fix'],
  'rows':[
   ['10 purchase orders','Small sample for a high risk','Analyse every order above the limit + a sample of 40'],
   ['Manager interview','A single method','Add document inspection and the change log'],
   ['No access review','A gap in the top risk','Extract the access report from the system'],
   ['A new auditor unsupervised','A competency gap','Direct supervision and review of work']]},
 {'type':'calc','title':'Hours after the correction',
  'lines':[
   ['Analysis of all orders above the limit (240 orders)','24 hours'],
   ['Document testing of a 40-order sample','20 hours'],
   ['Access and change log review','12 hours'],
   ['Interviews and walkthrough','10 hours'],
   ['Supervisory review and reporting','18 hours'],
   ['Total','84 hours'],
   ['Available budget','120 hours'],
   ['Remaining','36 hours (can widen price testing)']]},
 {'type':'note','t':'Note the correction did not exhaust the budget; the poor programme was not cheaper, it was lower coverage at nearly the same cost.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The programme turns risks into procedures, evidence and criteria.',
   'Three test types: design, effectiveness, efficiency.',
   'Methods: documents, reperformance, analytics, observation, walkthrough, enquiry.',
   'High risk needs at least two methods.',
   'Resources: financial, human, technology, external.',
   'Limitations are documented, reported and managed with alternatives.',
   'No silent reduction of scope.']},
 {'type':'note','t':'Common mistakes: a general programme without specific procedures; a small sample for a high risk; relying on interviews alone; and not reviewing the programme before fieldwork starts.'},
]

en_s6 = [
 {'type':'p','t':'The work programme turns the assessment into executable steps, each with a procedure, evidence, criterion, performer and time. Methods follow the domain and the risk, resources are estimated from the programme rather than before it, and limitations are managed with a documented decision.'},
 {'type':'ul','items':[
   'Every programme item links to a risk.',
   'Expected evidence is defined in advance.',
   'The method follows the risk’s nature.',
   'Resources are calculated from the programme.',
   'Limitations are declared, not hidden.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is the programme built?','From prioritised risks to a procedure, evidence and criterion'],
   ['Which test type?','Design, effectiveness or efficiency depending on the objective'],
   ['Which method?','By domain and risk; two methods for high risk'],
   ['How are resources estimated?','From programme hours plus supervision and reporting'],
   ['What if resources fall short?','Document the effect, offer alternatives, obtain a documented decision']]},
]

en['mcq'] = [
 {'q':'What must every work programme item include?',
  'opts':['Only the performer’s name',
          'The risk, the procedure, the expected evidence and the criterion',
          'Only the cost estimate',
          'The responsible department'],
  'a':1,
  'why':'A good item links the risk to a specific procedure, expected evidence and a criterion; otherwise the programme becomes a meaningless activity list.'},
 {'q':'Examining system configuration and user access primarily proves:',
  'opts':['Operating effectiveness over the year',
          'The design of the automated control and that prevention exists',
          'Control efficiency',
          'Employee compliance with policy'],
  'a':1,
  'why':'Configuration testing proves design and the existence of prevention. Operating effectiveness needs case testing and logs across the period.'},
 {'q':'A high risk is covered only by “interview the manager”. What is the fix?',
  'opts':['Repeat the interview',
          'Add document inspection and data analysis to corroborate what was said',
          'Accept the manager’s view',
          'Postpone the engagement'],
  'a':1,
  'why':'Interviews explain but do not prove. High risk needs independent corroboration through documents or analysis.'},
 {'q':'Where are engagement resources estimated from?',
  'opts':['From the available budget first',
          'From the programme’s procedure hours plus supervision and reporting',
          'From the number of available auditors only',
          'From last year’s budget'],
  'a':1,
  'why':'Estimation starts from the programme and is then compared with available resources. Starting from what is available produces concealed under-coverage.'},
 {'q':'What is the best alternative when hours fall short for a high-risk engagement?',
  'opts':['Quietly reduce the sample',
          'Automate testing or analyse the full population with data tools',
          'Postpone the engagement a year',
          'Rely on management’s work'],
  'a':1,
  'why':'Automation and full-population analysis raise coverage at the same hours. Silent reduction breaches due professional care.'},
 {'q':'What distinguishes efficiency testing from effectiveness testing?',
  'opts':['There is no difference',
          'Efficiency compares the control’s cost with the risk it reduces',
          'Efficiency applies only to automated controls',
          'Effectiveness is measured by cost'],
  'a':1,
  'why':'Effectiveness asks whether the control works; efficiency asks whether its cost is below the risk it prevents.'},
 {'q':'Why does a supervisor review the work programme before fieldwork?',
  'opts':['For formal approval',
          'To confirm risk coverage and the suitability of procedures and evidence',
          'To reduce team hours',
          'To satisfy management'],
  'a':1,
  'why':'Early supervisory review catches gaps before time is spent and confirms the programme addresses the highest risks rather than the easiest work.'},
 {'q':'What is the effect of resource limits on scope?',
  'opts':['None if the team is experienced',
          'Coverage is reduced and the effect must be documented and reported',
          'The engagement is automatically cancelled',
          'The sample is increased to compensate'],
  'a':1,
  'why':'Fewer resources reduce coverage, which must be documented and reported so the authority can decide: more resources, formal acceptance, or a plan change.'},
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

d = {'slug':'c2-03','crumb_ar':'الجزء الثاني · القسم أ · الموضوع ٣','crumb_en':'Part 2 · Section A · Topic 3',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-03.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
