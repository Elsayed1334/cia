# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التقنية والتحليلات وخرائط العمليات'
ar['sub'] = ('الجزء الثاني · القسم ب — خيارات التقنية التي يستخدمها المراجع الداخلي (الذكاء الاصطناعي، تعلّم الآلة، '
             'الأتمتة، المراقبة المستمرة، لوحات المعلومات، وحدات التدقيق المدمجة)، أنواع البيانات، '
             'عملية تحليل البيانات، وأساليب التحليل وخرائط العمليات (المعايير 14.3 و14.4).')

ar['tree'] = [
 {'t': 'خيارات التقنية', 'kids': [
   'الذكاء الاصطناعي وتعلّم الآلة',
   'أتمتة العمليات الروبوتية',
   'المراقبة المستمرة',
   'لوحات المعلومات',
   'وحدات التدقيق المدمجة']},
 {'t': 'أنواع البيانات', 'kids': [
   'مهيكلة: جداول وقواعد بيانات',
   'غير مهيكلة: نصوص وبريد ومستندات',
   'شبه مهيكلة: JSON وXML وسجلات',
   'جودة البيانات وتنظيفها']},
 {'t': 'عملية تحليل البيانات', 'kids': [
   'تحديد الهدف',
   'الحصول على البيانات',
   'تطبيع البيانات وتنظيفها',
   'التحليل',
   'تفسير النتائج وتوصيلها']},
 {'t': 'أساليب التحليل', 'kids': [
   'تحليلي تشخيصي (لماذا حدث)',
   'تنبؤي (ما سيحدث)',
   'إرشادي (ما ينبغي فعله)',
   'كشف الشذوذ',
   'تحليل النصوص']},
 {'t': 'خرائط العمليات', 'kids': [
   'تحديد أجزاء التدفق',
   'السير الإجرائي والملاحظة',
   'مصفوفة المسؤوليات (RACI)',
   'تحديد نقاط الخطر والضوابط']},
]

s1 = [
 {'type':'p','t':'التقنية لم تغيّر غرض المراجعة، لكنها غيّرت طريقة الحصول على الدليل. بدل عينة من ٤٠ معاملة، يمكن تحليل كل المعاملات في دقائق؛ وبدل مراجعة سنوية، يمكن مراقبة مؤشرات باستمرار. لكن الأداة لا تُغني عن الحكم: تحليل بيانات بلا هدف واضح ينتج أرقامًا بلا معنى.'},
 {'type':'p','t':'خرائط العمليات هي الأداة التي تسبق التحليل: قبل أن تسأل «كم معاملة تجاوزت الحد؟» يجب أن تعرف أين تُنشأ المعاملة، ومن يعتمدها، وأين تُسجل. الخريطة تكشف نقاط الخطر والضوابط وتحدد البيانات المطلوبة.'},
 {'type':'note','t':'قاعدة: الأداة تتبع السؤال. ابدأ بسؤال المراجعة ثم اختر البيانات والأسلوب، لا العكس.'},
]

s2 = [
 {'type':'h','t':'١) خيارات التقنية ومتى تُستخدم'},
 {'type':'table','title':'الأداة، الاستخدام، والحدود',
  'head':['الأداة','الاستخدام','الحدود'],
  'rows':[
   ['تحليل بيانات كامل','فحص كل المعاملات بحثًا عن أنماط','جودة البيانات وتنظيفها'],
   ['المراقبة المستمرة','مؤشرات آلية تنبه عند تجاوز','ضبط العتبات وتفادي الإنذارات الكاذبة'],
   ['أتمتة العمليات (RPA)','تنفيذ إجراءات متكررة كالمطابقات','تحتاج حوكمة وسجل تنفيذ'],
   ['تعلّم الآلة','كشف شذوذ وتصنيف مخاطر','يحتاج بيانات تدريب وتفسير النتائج'],
   ['لوحات المعلومات','عرض مؤشرات للإدارة والمجلس','تعتمد على دقة المصدر'],
   ['وحدات التدقيق المدمجة','تسجيل معاملات مشبوهة داخل النظام','تتطلب تعاون تقنية المعلومات']]},
 {'type':'h','t':'٢) أنواع البيانات وجودتها'},
 {'type':'p','t':'البيانات المهيكلة (جداول، قواعد بيانات) أسهل في التحليل. غير المهيكلة (بريد، عقود، محاضر) تحتاج معالجة نصية. شبه المهيكلة (سجلات، JSON) تحتاج تحويلًا. وأيًا كان النوع، جودة البيانات هي العامل الحاسم: قيم ناقصة، تكرارات، أرقام هواتف بصيغ مختلفة، أسماء موردين مكتوبة بأكثر من صورة — كلها تُنتج نتائج خاطئة إن لم تُنظَّف.'},
 {'type':'h','t':'٣) عملية تحليل البيانات'},
 {'type':'ol','items':[
   'تحديد الهدف: ما السؤال الذي يجيب عنه التحليل؟',
   'الحصول على البيانات من مصدرها الأصلي وبصلاحية موثقة.',
   'التطبيع: توحيد الصيغ والتواريخ والأسماء.',
   'التنظيف: معالجة النواقص والتكرارات والقيم الشاذة.',
   'التحليل: تطبيق الاختبار المناسب للسؤال.',
   'التحقق: مراجعة النتائج ومقارنتها بمصدر ثانٍ.',
   'التوصيل: عرض النتيجة مع منهجها وحدودها.']},
 {'type':'h','t':'٤) أساليب التحليل'},
 {'type':'table','title':'الأسلوب والسؤال الذي يجيب عنه',
  'head':['الأسلوب','السؤال','مثال'],
  'rows':[
   ['تشخيصي','لماذا حدث هذا؟','لماذا ارتفعت مرتجعات المبيعات في فرع معين؟'],
   ['تنبؤي','ما سيحدث؟','تقدير أعمار المدينين بعد ٩٠ يومًا'],
   ['إرشادي','ما ينبغي فعله؟','أي موردين يجب مراجعة عقودهم أولًا؟'],
   ['كشف الشذوذ','ما الخارج عن النمط؟','فواتير بمبالغ متطابقة في تواريخ متقاربة'],
   ['تحليل النصوص','ما تقوله المستندات؟','تصنيف شكاوى العملاء بحسب الموضوع']]},
 {'type':'h','t':'٥) خرائط العمليات ومصفوفة المسؤوليات'},
 {'type':'p','t':'الخريطة الجيدة تحدد: نقطة البداية والنهاية، الخطوات، من ينفّذ كل خطوة، النظام المستخدم، المخرجات، ونقاط القرار. ثم تُضاف طبقة المخاطر والضوابط. مصفوفة المسؤوليات (من ينفّذ، من يعتمد، من يُستشار، من يُبلَّغ) تكشف بسرعة تعارضات الأدوار والفجوات.'},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُطلب اختيار أسلوب أو أداة مناسبة لهدف. القاعدة: إذا كان الهدف كشف نمط على مستوى المجتمع فالأسلوب تحليل كامل؛ وإذا كان الهدف فهم سبب فالأسلوب تشخيصي مع مقابلات؛ وإذا كان الهدف تنبيه مستمر فالمراقبة المستمرة.'},
 {'type':'table','title':'الهدف والأسلوب المناسب',
  'head':['الهدف','الأسلوب'],
  'rows':[
   ['كشف كل الحالات فوق حد الاعتماد','تحليل كامل مع اختبار حدود'],
   ['فهم سبب تأخر الدفع','تحليل تشخيصي + مقابلات'],
   ['تنبيه عند تجاوز عتبة','مراقبة مستمرة بعتبات مضبوطة'],
   ['تصنيف شكاوى العملاء','تحليل نصوص'],
   ['تقدير الخسارة المتوقعة','تحليل تنبؤي']]},
 {'type':'p','t':'تحذير مهم: الإنذارات الكاذبة تقتل الأداة. المراقبة المستمرة بعتبات غير مضبوطة تنتج مئات التنبيهات، فيتوقف الفريق عن متابعتها. ضبط العتبة جزء من التصميم لا تفصيل تقني.'},
]

s4 = [
 {'type':'p','t':'شركة توزيع: ٢٤٠ ألف سطر معاملات شراء سنويًا. الفريق اعتاد عينة ٤٠ معاملة. طُلب تحليل كامل لاختبار الاعتماد المزدوج. البيانات من ثلاثة أنظمة: أوامر الشراء، الاستلام، الدفع، مع اختلاف في صيغة أسماء الموردين.'},
 {'type':'table','title':'خطوات التحليل والقرار',
  'head':['الخطوة','القرار'],
  'rows':[
   ['تحديد الهدف','كشف الأوامر بلا اعتماد ثانٍ فوق الحد'],
   ['الحصول على البيانات','استخراج من الأنظمة الثلاثة بصلاحية موثقة'],
   ['التطبيع','توحيد أسماء الموردين والتواريخ والمبالغ'],
   ['التنظيف','استبعاد ٣٬١٠٠ سطر مكرر و٤٥٠ سطرًا ناقصًا'],
   ['التحليل','مطابقة الأوامر بالاعتمادات والاستلام والدفع'],
   ['التحقق','مراجعة ٢٠ حالة يدويًا'],
   ['التوصيل','نتيجة مع منهج وحدود وعدد الحالات']]},
 {'type':'calc','title':'من العينة إلى المجتمع',
  'lines':[
   ['معاملات الشراء السنوية','٢٤٠٬٠٠٠'],
   ['العينة القديمة','٤٠ (٠٫٠١٧٪)'],
   ['الأوامر فوق الحد','١٨٬٤٠٠'],
   ['الأوامر بلا اعتماد ثانٍ (تحليل كامل)','١٬١٠٤ (٦٪)'],
   ['قيمة الحالات','٢٬٧٦٠٬٠٠٠ ريال'],
   ['الحالات التي كانت العينة ستكشفها (تقدير)','٢ حالة'],
   ['القرار','اعتماد التحليل الكامل كأسلوب دائم للمخاطر العالية']]},
 {'type':'note','t':'الفرق بين ٢ حالة و١٬١٠٤ حالة هو الفرق بين عينة وتحليل. هذا هو سبب تفضيل أساليب التحليل في المخاطر العالية.'},
]

s5 = [
 {'type':'ul','items':[
   'الأداة تتبع السؤال لا العكس.',
   'أنواع البيانات: مهيكلة وغير مهيكلة وشبه مهيكلة.',
   'جودة البيانات شرط لصحة أي تحليل.',
   'خطوات التحليل: هدف، حصول، تطبيع، تنظيف، تحليل، تحقق، توصيل.',
   'أساليب: تشخيصي، تنبؤي، إرشادي، كشف شذوذ، تحليل نصوص.',
   'خرائط العمليات تكشف نقاط الخطر والضوابط.',
   'الإنذارات الكاذبة تُفقد الأداة قيمتها.']},
 {'type':'note','t':'أخطاء شائعة: تحليل بلا هدف؛ إهمال تنظيف البيانات؛ الاعتماد على لوحة معلومات دون التحقق من المصدر؛ وضبط عتبات مراقبة غير واقعية.'},
]

s6 = [
 {'type':'p','t':'التقنية توسّع نطاق الاختبار وتقلل الوقت، لكنها تحتاج هدفًا واضحًا وبيانات نظيفة وأسلوبًا مناسبًا وتفسيرًا مهنيًا. وخرائط العمليات تسبق التحليل لأنها تحدد أين تُنشأ البيانات وأين تكمن المخاطر.'},
 {'type':'ul','items':[
   'حدد السؤال قبل الأداة.',
   'نظّف البيانات قبل التحليل.',
   'اختر الأسلوب حسب السؤال.',
   'اضبط العتبات لتفادي الإنذارات الكاذبة.',
   'وثّق المنهج والحدود مع النتيجة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما الأداة المناسبة؟','حسب سؤال المراجعة وحجم البيانات'],
   ['كيف تُضمن صحة النتيجة؟','تطبيع وتنظيف ثم تحقق بمصدر ثانٍ'],
   ['متى نستخدم تحليلًا كاملًا؟','عند المخاطر العالية أو مجتمع كبير'],
   ['متى نستخدم المراقبة المستمرة؟','عند الحاجة لتنبيه لحظي بعتبات مضبوطة'],
   ['ما قيمة خريطة العملية؟','تحديد الخطوات والمسؤوليات ونقاط الخطر والبيانات']]},
]

ar['mcq'] = [
 {'q':'ما الذي يحدد اختيار أسلوب التحليل؟',
  'opts':['توفر الأداة',
          'سؤال المراجعة وطبيعة البيانات والمخاطرة',
          'طلب الإدارة',
          'عدد المراجعين'],
  'a':1,
  'why':'السؤال يقود الأسلوب، ثم تأتي البيانات والمخاطرة. اختيار الأداة أولًا ينتج تحليلًا لا يجيب عن شيء.'},
 {'q':'أي مما يلي بيانات غير مهيكلة؟',
  'opts':['جدول فواتير','رسائل بريد إلكتروني','قاعدة بيانات موردين','ملف Excel للمخزون'],
  'a':1,
  'why':'البريد والمستندات النصية بيانات غير مهيكلة تحتاج معالجة نصية، بينما الجداول وقواعد البيانات مهيكلة.'},
 {'q':'لماذا يُعد تنظيف البيانات خطوة جوهرية؟',
  'opts':['لتقليل حجم الملف',
          'لأن التكرارات والنواقص واختلاف الصيغ تُنتج نتائج خاطئة',
          'لأن النظام يطلب ذلك',
          'لتسريع العرض'],
  'a':1,
  'why':'التحليل يعتمد على البيانات كما هي. تكرار أو اسم مورد بصيغتين يُنتج نتائج مضللة، فالتنظيف شرط صحة.'},
 {'q':'متى تكون المراقبة المستمرة فعالة؟',
  'opts':['عندما تكون العتبات مضبوطة وتُدار الإنذارات',
          'عندما تكون كل المعاملات مشبوهة',
          'عندما لا توجد بيانات',
          'عندما تُستخدم بدلًا من المراجعة السنوية'],
  'a':0,
  'why':'المراقبة المستمرة تعمل بعتبات مضبوطة وإدارة للإنذارات. العتبات غير الواقعية تنتج إنذارات كاذبة تُفقدها قيمتها.'},
 {'q':'ما فائدة خريطة العملية قبل التحليل؟',
  'opts':['تقليل عدد الأسئلة',
          'تحديد الخطوات والمسؤوليات والأنظمة ونقاط الخطر والبيانات المطلوبة',
          'استبدال الاختبار',
          'إثبات كفاءة الإدارة'],
  'a':1,
  'why':'الخريطة تحدد أين تُنشأ البيانات وأين تكمن المخاطر، وهي شرط لاختيار الاختبار والبيانات الصحيحة.'},
 {'q':'أي أسلوب يجيب عن سؤال «لماذا ارتفعت المرتجعات في فرع معين؟»',
  'opts':['تنبؤي','تشخيصي','إرشادي','تحليل نصوص'],
  'a':1,
  'why':'السؤال سببي، والأسلوب التشخيصي هو الذي يفسر الأسباب، بينما التنبؤي يتوقع والإرشادي يوصي.'},
 {'q':'ما الخطر الرئيسي في استخدام لوحة معلومات إدارية؟',
  'opts':['صعوبة القراءة',
          'الاعتماد على دقة المصدر وعدم التحقق منها',
          'الحاجة لتدريب',
          'التكلفة'],
  'a':1,
  'why':'اللوحة تعرض ما في المصدر؛ إذا كان المصدر غير دقيق أو غير مكتمل، فالنتيجة مضللة رغم شكلها المقنع.'},
 {'q':'ما الترتيب الصحيح لعملية تحليل البيانات؟',
  'opts':['تحليل ثم تنظيف ثم حصول على البيانات',
          'هدف ثم حصول على البيانات ثم تطبيع وتنظيف ثم تحليل ثم تحقق ثم توصيل',
          'حصول على البيانات ثم توصيل ثم تحليل',
          'تنظيف ثم هدف ثم توصيل'],
  'a':1,
  'why':'الهدف أولًا، ثم البيانات، ثم التطبيع والتنظيف، ثم التحليل والتحقق والتوصيل. أي إعادة ترتيب تُضعف صحة النتيجة.'},
]

en = {}
en['title'] = 'Technology, analytics and process mapping'
en['sub'] = ('Part 2 · Section B — technology options available to the internal auditor (AI, machine learning, '
             'automation, continuous monitoring, dashboards, embedded audit modules), data types, the data analytics '
             'process, analysis methods and process mapping (Standards 14.3 and 14.4).')

en['tree'] = [
 {'t': 'Technology options', 'kids': [
   'AI and machine learning',
   'Robotic process automation',
   'Continuous monitoring',
   'Dashboards',
   'Embedded audit modules']},
 {'t': 'Data types', 'kids': [
   'Structured: tables and databases',
   'Unstructured: text, email, documents',
   'Semi-structured: JSON, XML, logs',
   'Data quality and cleansing']},
 {'t': 'The analytics process', 'kids': [
   'Define the objective',
   'Obtain the data',
   'Normalise and cleanse',
   'Analyse',
   'Interpret and communicate']},
 {'t': 'Analysis methods', 'kids': [
   'Diagnostic (why it happened)',
   'Predictive (what will happen)',
   'Prescriptive (what to do)',
   'Anomaly detection',
   'Text analysis']},
 {'t': 'Process mapping', 'kids': [
   'Define the flow segments',
   'Walkthroughs and observation',
   'Responsibility matrix (RACI)',
   'Identify risk points and controls']},
]

en_s1 = [
 {'type':'p','t':'Technology has not changed the purpose of auditing, but it has changed how evidence is obtained. Instead of a sample of 40 transactions, every transaction can be analysed in minutes; instead of an annual review, indicators can be monitored continuously. But a tool does not replace judgement: analysis without a clear objective produces numbers with no meaning.'},
 {'type':'p','t':'Process maps come before analysis: before asking “how many transactions exceeded the limit?” you must know where the transaction is created, who approves it and where it is recorded. The map exposes risk points and controls and defines the data required.'},
 {'type':'note','t':'Rule: the tool follows the question. Start with the audit question, then choose the data and the method, not the reverse.'},
]

en_s2 = [
 {'type':'h','t':'1) Technology options and when they are used'},
 {'type':'table','title':'Tool, use and limits',
  'head':['Tool','Use','Limits'],
  'rows':[
   ['Full-population analytics','Examine all transactions for patterns','Data quality and cleansing'],
   ['Continuous monitoring','Automated indicators that alert on exceptions','Threshold calibration and false positives'],
   ['Robotic process automation','Run repetitive procedures such as matching','Needs governance and an execution log'],
   ['Machine learning','Anomaly detection and risk classification','Needs training data and explainable results'],
   ['Dashboards','Present indicators to management and the board','Depend on source accuracy'],
   ['Embedded audit modules','Record suspicious transactions inside the system','Requires IT cooperation']]},
 {'type':'h','t':'2) Data types and quality'},
 {'type':'p','t':'Structured data (tables, databases) is easiest to analyse. Unstructured data (email, contracts, minutes) needs text processing. Semi-structured data (logs, JSON) needs conversion. Whatever the type, data quality is decisive: missing values, duplicates, phone numbers in different formats and supplier names spelled several ways all produce wrong results unless cleansed.'},
 {'type':'h','t':'3) The data analytics process'},
 {'type':'ol','items':[
   'Define the objective: which question does the analysis answer?',
   'Obtain the data from its source with documented authority.',
   'Normalise: unify formats, dates and names.',
   'Cleanse: handle gaps, duplicates and outliers.',
   'Analyse: apply the test that fits the question.',
   'Validate: review the results against a second source.',
   'Communicate: present the result with its method and limits.']},
 {'type':'h','t':'4) Analysis methods'},
 {'type':'table','title':'Method and the question it answers',
  'head':['Method','Question','Example'],
  'rows':[
   ['Diagnostic','Why did this happen?','Why did sales returns rise in one branch?'],
   ['Predictive','What will happen?','Estimate receivables ageing after 90 days'],
   ['Prescriptive','What should be done?','Which supplier contracts should be reviewed first?'],
   ['Anomaly detection','What is outside the pattern?','Invoices with identical amounts on close dates'],
   ['Text analysis','What do the documents say?','Classify customer complaints by topic']]},
 {'type':'h','t':'5) Process maps and responsibility matrices'},
 {'type':'p','t':'A good map defines the start and end, the steps, who performs each step, the system used, the outputs and the decision points. A risk and control layer is then added. The responsibility matrix (who performs, who approves, who is consulted, who is informed) quickly exposes role conflicts and gaps.'},
]

en_s3 = [
 {'type':'p','t':'Questions ask you to choose a method or tool for an objective. The rule: if the objective is to detect a pattern across the population, use full-population analysis; if it is to understand a cause, use diagnostic analysis with interviews; if it is continuous alerting, use continuous monitoring.'},
 {'type':'table','title':'Objective and suitable method',
  'head':['Objective','Method'],
  'rows':[
   ['Detect all cases above an approval limit','Full-population analysis with threshold testing'],
   ['Understand why payment is late','Diagnostic analysis plus interviews'],
   ['Alert when a threshold is exceeded','Continuous monitoring with calibrated thresholds'],
   ['Classify customer complaints','Text analysis'],
   ['Estimate expected loss','Predictive analysis']]},
 {'type':'p','t':'An important warning: false positives kill a tool. Continuous monitoring with badly set thresholds produces hundreds of alerts, so the team stops following them. Calibrating the threshold is part of the design, not a technical detail.'},
]

en_s4 = [
 {'type':'p','t':'A distribution company: 240,000 procurement transaction lines a year. The team was used to a sample of 40. A full analysis was requested to test dual approval. Data came from three systems (purchase orders, goods receipt, payment), with inconsistent supplier name formats.'},
 {'type':'table','title':'Analysis steps and decisions',
  'head':['Step','Decision'],
  'rows':[
   ['Define the objective','Detect orders above the limit without a second approval'],
   ['Obtain the data','Extract from the three systems with documented authority'],
   ['Normalise','Unify supplier names, dates and amounts'],
   ['Cleanse','Remove 3,100 duplicate lines and 450 incomplete lines'],
   ['Analyse','Match orders to approvals, receipts and payments'],
   ['Validate','Manually review 20 cases'],
   ['Communicate','A result with method, limits and case counts']]},
 {'type':'calc','title':'From sample to population',
  'lines':[
   ['Annual procurement transactions','240,000'],
   ['Old sample','40 (0.017%)'],
   ['Orders above the limit','18,400'],
   ['Orders without a second approval (full analysis)','1,104 (6%)'],
   ['Value of the cases','SAR 2,760,000'],
   ['Cases the sample would have found (estimated)','2'],
   ['Decision','Adopt full analysis as the standing method for high risks']]},
 {'type':'note','t':'The gap between 2 cases and 1,104 is the gap between a sample and an analysis. That is why analytics are preferred for high risks.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The tool follows the question, not the reverse.',
   'Data types: structured, unstructured and semi-structured.',
   'Data quality is a condition for any valid analysis.',
   'Steps: objective, obtain, normalise, cleanse, analyse, validate, communicate.',
   'Methods: diagnostic, predictive, prescriptive, anomaly detection, text analysis.',
   'Process maps expose risk points and controls.',
   'False positives destroy a tool’s value.']},
 {'type':'note','t':'Common mistakes: analysis without an objective; skipping data cleansing; trusting a dashboard without verifying its source; and setting unrealistic monitoring thresholds.'},
]

en_s6 = [
 {'type':'p','t':'Technology widens testing scope and cuts time, but it needs a clear objective, clean data, a fitting method and professional interpretation. Process maps come first because they show where data is created and where risk sits.'},
 {'type':'ul','items':[
   'Define the question before the tool.',
   'Cleanse data before analysing it.',
   'Choose the method by the question.',
   'Calibrate thresholds to avoid false positives.',
   'Document the method and limits with the result.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Which tool fits?','By the audit question and data volume'],
   ['How is validity ensured?','Normalise and cleanse, then validate against a second source'],
   ['When is full-population analysis used?','For high risk or a large population'],
   ['When is continuous monitoring used?','When instant alerting with calibrated thresholds is needed'],
   ['What is the value of a process map?','It defines steps, responsibilities, risk points and data']]},
]

en['mcq'] = [
 {'q':'What determines the choice of analysis method?',
  'opts':['Tool availability',
          'The audit question, the data and the risk',
          'A management request',
          'Team size'],
  'a':1,
  'why':'The question drives the method, then data and risk shape it. Starting from the tool produces analysis that answers nothing.'},
 {'q':'Which of the following is unstructured data?',
  'opts':['An invoice table','Emails','A supplier database','An Excel inventory file'],
  'a':1,
  'why':'Email and narrative documents are unstructured and need text processing, while tables and databases are structured.'},
 {'q':'Why is data cleansing essential?',
  'opts':['To reduce file size',
          'Because duplicates, gaps and format differences produce wrong results',
          'Because the system requires it',
          'To speed up display'],
  'a':1,
  'why':'Analysis reflects the data as given. A duplicate or a supplier name in two formats produces misleading results, so cleansing is a condition of validity.'},
 {'q':'When is continuous monitoring effective?',
  'opts':['When thresholds are calibrated and alerts are managed',
          'When every transaction is suspicious',
          'When there is no data',
          'When used instead of an annual audit'],
  'a':0,
  'why':'Continuous monitoring works with calibrated thresholds and alert management. Unrealistic thresholds generate false positives and destroy its value.'},
 {'q':'What is the value of a process map before analysis?',
  'opts':['Fewer questions',
          'It defines steps, responsibilities, systems, risk points and required data',
          'It replaces testing',
          'It proves management competence'],
  'a':1,
  'why':'The map shows where data is created and where risk sits, which is a precondition for choosing the right test and data.'},
 {'q':'Which method answers “why did returns rise in one branch?”',
  'opts':['Predictive','Diagnostic','Prescriptive','Text analysis'],
  'a':1,
  'why':'The question is causal, and diagnostic analysis explains causes, while predictive forecasts and prescriptive recommends.'},
 {'q':'What is the main risk in relying on a management dashboard?',
  'opts':['It is hard to read',
          'Relying on source accuracy without verifying it',
          'It needs training',
          'Its cost'],
  'a':1,
  'why':'A dashboard shows what the source contains; if the source is inaccurate or incomplete, the result is misleading despite its polished look.'},
 {'q':'What is the correct order of the analytics process?',
  'opts':['Analyse, cleanse, obtain data',
          'Objective, obtain data, normalise and cleanse, analyse, validate, communicate',
          'Obtain data, communicate, analyse',
          'Cleanse, objective, communicate'],
  'a':1,
  'why':'Objective first, then data, normalisation and cleansing, analysis, validation and communication. Any reordering weakens the result’s validity.'},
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

d = {'slug':'c2-05','crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٥','crumb_en':'Part 2 · Section B · Topic 5',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-05.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
