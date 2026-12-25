# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إدارة مخاطر الغش والضوابط الوقائية والكشفية'
ar['sub'] = ('الجزء الأول · القسم د — تقييم عملية إدارة مخاطر الغش، نبرة القيادة من الأعلى، فصل المهام وحدود الصلاحيات، '
             'الضوابط الكاشفة: قنوات الإبلاغ والمطابقات والمراجعة الإشرافية وتحليل البيانات، '
             'وكيف يبلّغ المراجع عن مؤشرات الغش التي يجدها أثناء المهمة.')

ar['tree'] = [
 {'t': 'عملية إدارة مخاطر الغش', 'kids': [
   'تقييم مخاطر الغش دوريًا',
   'منع ثم كشف ثم استجابة',
   'مسؤوليات محددة لكل مستوى',
   'متابعة وتقارير للمجلس']},
 {'t': 'الضوابط الوقائية', 'kids': [
   'نبرة القيادة ومدونة السلوك',
   'فصل المهام ومصفوفة التعارض',
   'حدود الصلاحيات والاعتمادات',
   'سياسة الهدايا وتضارب المصالح',
   'فحص الموردين والموظفين']},
 {'t': 'الضوابط الكاشفة', 'kids': [
   'قناة إبلاغ مستقلة (المخبرون)',
   'المطابقات والتسويات',
   'المراجعة الإشرافية للمستندات',
   'تحليل البيانات وأنماط الاستثناء',
   'جرد مفاجئ وزيارات ميدانية']},
 {'t': 'الاستجابة', 'kids': [
   'خطة استجابة للحوادث',
   'تحقيق مستقل',
   'إصلاح الضابط بعد الحادث',
   'إبلاغ المجلس والجهات عند اللزوم']},
 {'t': 'دور المراجع الداخلي', 'kids': [
   'تقييم العملية لا إدارتها',
   'الإبلاغ عن المؤشرات أثناء المهمة',
   'التنسيق مع التحقيقات السابقة',
   'تقييم كفاية الاستجابة بعد الحادث']},
]

s1 = [
 {'type':'p','t':'إدارة مخاطر الغش ليست قناة إبلاغ فقط، بل عملية كاملة: تقييم دوري للمخاطر، ضوابط تمنع، ضوابط تكشف، واستجابة منظمة عند وقوع حادث. المنشأة التي تملك قناة إبلاغ بلا تقييم مخاطر ولا استجابة منظمة تعرف بالغش بعد سنوات، لا في وقت مناسب.'},
 {'type':'p','t':'الضوابط الوقائية تغلق الفرصة: فصل المهام، حدود الصلاحيات، فحص الموردين. والكاشفة تلتقط ما تجاوز الوقاية: مطابقات، مراجعة إشرافية، تحليل بيانات، جرد مفاجئ. المنشأة الناضجة تستخدم الاثنين، لأن الوقاية وحدها لا تكفي والكشف وحده متأخر.'},
 {'type':'note','t':'قاعدة: كل ضابط ضد الغش يُقيَّم بسؤالين — هل يغلق الفرصة فعلًا؟ وهل تكلفته أقل من الخسارة المتوقعة؟'},
]

s2 = [
 {'type':'h','t':'١) عناصر عملية إدارة مخاطر الغش'},
 {'type':'table','title':'العنصر وما يُختبر فيه',
  'head':['العنصر','ما يجب أن يوجد','ما يُختبر'],
  'rows':[
   ['تقييم مخاطر الغش','تقييم دوري يغطي الأنماط والعمليات','هل يشمل كل العمليات عالية التعرض؟'],
   ['الوقاية','فصل مهام، صلاحيات، سياسات، فحص أطراف','هل تعمل أم موجودة على الورق؟'],
   ['الكشف','قناة إبلاغ، مطابقات، تحليلات، جرد','هل تلتقط الحالات فعلًا؟'],
   ['الاستجابة','خطة، تحقيق مستقل، إصلاح الضابط','هل الاستجابة سريعة ومستقلة؟'],
   ['الحوكمة','مسؤوليات محددة وتقارير للمجلس','هل المجلس يرى المؤشرات والنتائج؟']]},
 {'type':'h','t':'٢) نبرة القيادة من الأعلى'},
 {'type':'p','t':'نبرة القيادة تُقاس بالسلوك لا بالخطاب: هل يُكافأ من يحقق الأرقام بأي طريقة؟ هل يُعاقب المدير الذي يتجاهل تحذيرًا؟ هل تُعالج شكوى ضد مسؤول كبير بنفس جدية الشكوى ضد موظف؟ المنشأة التي تحمي المسؤولين تعلّم الجميع أن الغش مكسب منخفض الخطر.'},
 {'type':'h','t':'٣) فصل المهام وحدود الصلاحيات'},
 {'type':'p','t':'فصل المهام يمنع أن يجمع شخص واحد بين التنفيذ والتسجيل والاعتماد. الطريقة العملية لاختباره: مصفوفة تعارض الأدوار في النظام، وعدّ التعارضات الفعلية. مثال: مستخدم يستطيع إنشاء مورد وإصدار أمر شراء واعتماده ودفعه يمثل تعارضًا رباعيًا.'},
 {'type':'table','title':'أمثلة تعارض الأدوار',
  'head':['الدور الأول','الدور الثاني','لماذا تعارض'],
  'rows':[
   ['إنشاء مورد','اعتماد أمر الشراء','يمكن إنشاء مورد صوري وشراء منه'],
   ['إصدار أمر شراء','استلام البضاعة','يمكن إثبات استلام وهمي'],
   ['الدفع','المطابقة البنكية','يمكن دفع مبالغ وإخفاؤها'],
   ['إعداد الرواتب','صرف الرواتب','يمكن إضافة موظف وهمي وصرفه'],
   ['تعديل سجل الموظف','اعتماد الترقية','يمكن تعديل الدرجة والراتب']]},
 {'type':'h','t':'٤) الضوابط الكاشفة'},
 {'type':'ul','items':[
   'قناة إبلاغ مستقلة تُدار خارج خط الإدارة المعنية، مع ضمان سرية المبلّغ وحمايته.',
   'مطابقات دورية بين السجلات الداخلية والمصادر الخارجية (بنك، مورد، جهة).',
   'مراجعة إشرافية موثقة للمستندات قبل الاعتماد، لا توقيع شكلي.',
   'تحليل بيانات دوري: فواتير مكررة، موردون بعناوين متطابقة، دفعات مقربة، تغييرات في بيانات الموردين.',
   'جرد مفاجئ وزيارات ميدانية للمواقع عالية المخاطر.',
   'مراجعة تغييرات صلاحيات المستخدمين ومنحها مؤقتًا.']},
 {'type':'h','t':'٥) الاستجابة والإبلاغ'},
 {'type':'p','t':'عند اكتشاف حالة، تحتاج المنشأة خطة استجابة: عزل الدليل، تحقيق مستقل، تقييم الأثر، إصلاح الضابط، وإبلاغ المجلس (والجهات عند اللزوم). الخطأ الشائع أن تُغلق الحالة بفصل الموظف دون إصلاح الضابط، فيتكرر الغش مع شخص آخر.'},
]

s3 = [
 {'type':'p','t':'أسئلة هذا الجزء تعرض عملية وتطلب تقييم كفايتها. ابحث عن ثلاث فجوات: هل يوجد تقييم مخاطر غش؟ هل الضوابط تمنع الفرصة؟ هل توجد كشفية حقيقية؟ ثم الإجراء: توصية بتصميم، لا لوم أفراد.'},
 {'type':'table','title':'الفجوة والتوصية المناسبة',
  'head':['الفجوة','التوصية'],
  'rows':[
   ['لا يوجد تقييم مخاطر غش','تقييم سنوي يغطي العمليات عالية التعرض'],
   ['صلاحيات مطلقة لمدير مشتريات','فصل مهام + حدود اعتماد + تقرير استثناءات'],
   ['قناة إبلاغ تحت المدير المالي','قناة مستقلة بإشراف لجنة المراجعة'],
   ['لا مراجعة إشرافية موثقة','مراجعة موثقة قبل الاعتماد مع عينة شهرية'],
   ['حالات سابقة أُغلقت بلا إصلاح','مراجعة سبب جذري وإصلاح تصميم + متابعة']]},
 {'type':'p','t':'الأرقام تُقنع الإدارة أكثر من الوصف. احسب عدد تعارضات الأدوار الفعلية، ونسبة البلاغات التي أدت إلى إجراء، ومتوسط زمن معالجة البلاغ، وقارنها بمؤشرات مرجعية داخلية أو خارجية.'},
]

s4 = [
 {'type':'p','t':'شركة خدمات: ١٤٠ مستخدمًا في نظام ERP، وقناة إبلاغ ورقية تُسلَّم لمدير الموارد البشرية الذي يرفعها للمدير المالي. تحليل صلاحيات أظهر ٣٧ تعارضًا فعليًا، ٩ منها تعارضات رباعية. خلال العام السابق: ٢٢ بلاغًا، ٣ أدت إلى إجراء، متوسط زمن الإغلاق ٩٦ يومًا.'},
 {'type':'table','title':'الوضع والتحليل',
  'head':['الوضع','التحليل','القرار'],
  'rows':[
   ['قناة إبلاغ ورقية عبر HR والمدير المالي','غير مستقلة وغير آمنة','قناة إلكترونية مستقلة بإشراف لجنة المراجعة'],
   ['٣٧ تعارض صلاحيات','فرصة مفتوحة للغش','إزالة التعارضات ومراجعة ربع سنوية'],
   ['٣ من ٢٢ بلاغًا أدت إلى إجراء','مؤشر ضعف في المعالجة','اختبار جودة المعالجة وإعادة تصميم العملية'],
   ['متوسط إغلاق ٩٦ يومًا','بطء يقلل الثقة','حد زمني ٣٠ يومًا مع تصعيد آلي']]},
 {'type':'calc','title':'مؤشرات القياس',
  'lines':[
   ['عدد المستخدمين','١٤٠'],
   ['تعارضات الأدوار المكتشفة','٣٧'],
   ['نسبة المستخدمين المتأثرين بالتعارض','٢٦٫٤٪'],
   ['البلاغات','٢٢'],
   ['البلاغات التي أدت إلى إجراء','٣ (١٣٫٦٪)'],
   ['متوسط زمن الإغلاق','٩٦ يومًا'],
   ['الهدف المقترح','٩٠٪ من التعارضات مغلقة خلال ٦٠ يومًا، و٧٠٪ من البلاغات مغلقة في ٣٠ يومًا']]},
 {'type':'p','t':'التوصية المتكاملة: (١) إزالة التعارضات الـ٣٧ وفق أولوية الخطر، (٢) قناة إبلاغ مستقلة إلكترونية بإشراف لجنة المراجعة، (٣) سياسة معالجة بحد زمني وتصعيد آلي، (٤) تقرير ربع سنوي للمجلس بمؤشرات البلاغات والتعارضات.'},
 {'type':'note','t':'انتبه: المراجع لا يغلق التعارضات بنفسه؛ يوصي وتنفّذ الإدارة، ثم يتابع. الإغلاق مسؤولية تنفيذية.'},
]

s5 = [
 {'type':'ul','items':[
   'إدارة مخاطر الغش: تقييم، وقاية، كشف، استجابة، حوكمة.',
   'نبرة القيادة تُقاس بالسلوك والمساءلة لا بالخطاب.',
   'فصل المهام يُختبر بمصفوفة تعارض الأدوار في النظام.',
   'الكشف: قناة إبلاغ مستقلة، مطابقات، مراجعة إشرافية، تحليل بيانات، جرد مفاجئ.',
   'الاستجابة: خطة، تحقيق مستقل، إصلاح الضابط، إبلاغ المجلس.',
   'إغلاق الحالة بلا إصلاح الضابط يعني تكرارها.',
   'المؤشرات تُقاس بالأرقام: تعارضات، نسبة بلاغات أدت إلى إجراء، زمن الإغلاق.']},
 {'type':'note','t':'أخطاء شائعة: قناة إبلاغ تحت الإدارة المعنية؛ اعتبار وجود سياسة كافيًا؛ إغلاق حالات بلا إصلاح تصميم؛ وقياس البلاغات بعددها لا بجودتها.'},
]

s6 = [
 {'type':'p','t':'إدارة مخاطر الغش عملية متكاملة تبدأ بتقييم المخاطر وتنتهي باستجابة منظمة. الوقاية تغلق الفرصة، والكشف يلتقط التجاوز، والاستجابة تصلح التصميم. المراجع الداخلي يقيّم كل ذلك بمؤشرات قابلة للقياس ويوصي بإصلاحات تصميمية.'},
 {'type':'ul','items':[
   'الفصل بين التنفيذ والتسجيل والاعتماد أساس الوقاية.',
   'المراجعة الإشرافية الموثقة ليست توقيعًا شكليًا.',
   'قناة الإبلاغ يجب أن تكون مستقلة ومحمية.',
   'تحليل البيانات يكشف أنماطًا لا تكشفها العينات.',
   'المؤشرات الرقمية تجعل التقييم قابلًا للنقاش.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُقيَّم عملية إدارة مخاطر الغش؟','بخمسة عناصر: تقييم، وقاية، كشف، استجابة، حوكمة'],
   ['كيف يُختبر فصل المهام؟','بمصفوفة تعارض الأدوار وعدد التعارضات الفعلية'],
   ['ما الضابط الكاشف الأهم عند ضعف الثقافة؟','قناة إبلاغ مستقلة ومحمية'],
   ['ماذا بعد حادث غش؟','تحقيق مستقل وإصلاح الضابط وإبلاغ المجلس'],
   ['هل يغلق المراجع التعارضات؟','لا؛ يوصي وتنفّذ الإدارة ويتابع']]},
]

ar['mcq'] = [
 {'q':'أي عنصر يغيب عن منشأة لديها قناة إبلاغ فقط ولا تقييم لمخاطر الغش ولا استجابة منظمة؟',
  'opts':['الحوكمة فقط',
          'تقييم مخاطر الغش والاستجابة والمنظمة الكاملة',
          'قناة الإبلاغ كافية',
          'لا شيء يغيب'],
  'a':1,
  'why':'قناة الإبلاغ عنصر واحد. العملية تحتاج تقييم مخاطر وضوابط وقائية وكشفية واستجابة منظمة وحوكمة وتقارير.'},
 {'q':'أي مما يلي يُعد تعارضًا في فصل المهام؟',
  'opts':['موظف يستلم البضاعة ويسجل الاستلام',
          'موظف ينشئ موردًا ويعتمد أمر الشراء ويدفع',
          'موظف يعد كشف الرواتب ويراجعه المدير',
          'موظف يعد المطابقة البنكية ويراجعها المشرف'],
  'a':1,
  'why':'الجمع بين إنشاء المورد والاعتماد والدفع يمكن من إنشاء مورد صوري والشراء منه والدفع له بلا رقيب.'},
 {'q':'ما الغرض الأساسي من المراجعة الإشرافية الموثقة؟',
  'opts':['تسريع العمل',
          'كشف الأخطاء والتجاوزات قبل الاعتماد',
          'تقليل عدد الموظفين',
          'استبدال المطابقة البنكية'],
  'a':1,
  'why':'المراجعة الإشرافية ضابط كاشف يكشف الخطأ أو التجاوز قبل أن يتحول إلى التزام. التوقيع الشكلي يفرغها من قيمتها.'},
 {'q':'قناة إبلاغ تُسلَّم لمدير الموارد البشرية وتُرفع للمدير المالي. ما المشكلة؟',
  'opts':['لا مشكلة',
          'غير مستقلة وغير محمية، وقد يكون المسؤول طرفًا في البلاغ',
          'بطيئة فقط',
          'تحتاج نموذجًا أفضل'],
  'a':1,
  'why':'القناة يجب أن تكون مستقلة عن خط الإدارة المعنية ومحمية للمبلّغ. مرورها بجهة قد تكون طرفًا يقتل الثقة.'},
 {'q':'بعد إثبات حالة غش، ما الإجراء الذي يمنع التكرار؟',
  'opts':['فصل الموظف فقط',
          'إصلاح الضابط الذي سمح بالغش مع تقييم الأثر وإبلاغ المجلس',
          'إصدار تعميم داخلي',
          'زيادة عدد الموظفين'],
  'a':1,
  'why':'فصل الموظف يعالج الفاعل لا السبب. إصلاح التصميم (فصل مهام، صلاحيات، كشف) هو ما يمنع تكرار الحالة.'},
 {'q':'أي مؤشر يقيس جودة معالجة البلاغات؟',
  'opts':['عدد البلاغات فقط',
          'نسبة البلاغات التي أدت إلى إجراء ومتوسط زمن الإغلاق',
          'عدد صفحات سياسة الإبلاغ',
          'عدد موظفي الموارد البشرية'],
  'a':1,
  'why':'العدد وحده لا يقول شيئًا عن الجودة. نسبة البلاغات التي أدت إلى إجراء والزمن يقيسان الفعالية.'},
 {'q':'أي ضابط كاشف يكشف موردًا وهميًا بفعالية أكبر؟',
  'opts':['تدريب الموظفين',
          'مطابقة بيانات الموردين مع ملفات الموظفين وتحليل أنماط الفواتير',
          'زيادة حدود الاعتماد',
          'تقليل عدد الموردين'],
  'a':1,
  'why':'المطابقة والتحليل يكشفان التكرار والعناوين والحسابات المشتركة وأنماط الفواتير، وهي علامات المورد الصوري.'},
 {'q':'ما دور المراجع الداخلي في إدارة مخاطر الغش؟',
  'opts':['إدارة العملية وتنفيذ الضوابط',
          'تقييم العملية والإبلاغ عن المؤشرات وتقييم كفاية الاستجابة',
          'إغلاق تعارضات الصلاحيات بنفسه',
          'التحقيق في كل بلاغ'],
  'a':1,
  'why':'الدور تقييمي: هل العملية مصممة وتعمل؟ مع الإبلاغ عن المؤشرات وتقييم الاستجابة. التنفيذ والإدارة والتحقيق مسؤوليات أخرى.'},
]

en = {}
en['title'] = 'Fraud risk management, preventive and detective controls'
en['sub'] = ('Part 1 · Section D — assessing the fraud risk management process, tone at the top, segregation of duties '
             'and authority limits, detective controls (reporting channels, reconciliations, supervisory review, data '
             'analytics), and how the auditor reports fraud indicators found during an engagement.')

en['tree'] = [
 {'t': 'The fraud risk management process', 'kids': [
   'Periodic fraud risk assessment',
   'Prevent, then detect, then respond',
   'Defined responsibilities at each level',
   'Monitoring and board reporting']},
 {'t': 'Preventive controls', 'kids': [
   'Tone at the top and a code of conduct',
   'Segregation of duties and a conflict matrix',
   'Authority limits and approvals',
   'Gifts and conflict-of-interest policies',
   'Supplier and employee screening']},
 {'t': 'Detective controls', 'kids': [
   'An independent reporting channel',
   'Reconciliations and adjustments',
   'Supervisory review of documents',
   'Data analytics and exception patterns',
   'Surprise counts and site visits']},
 {'t': 'Response', 'kids': [
   'An incident response plan',
   'An independent investigation',
   'Fixing the control after the event',
   'Reporting to the board and authorities when required']},
 {'t': 'Internal audit’s role', 'kids': [
   'Assess the process, do not run it',
   'Report indicators during the engagement',
   'Coordinate with prior investigations',
   'Assess the adequacy of the response']},
]

en_s1 = [
 {'type':'p','t':'Fraud risk management is not a reporting channel; it is a complete process: periodic risk assessment, controls that prevent, controls that detect, and an organized response when an event occurs. An organization with a hotline but no risk assessment and no response structure learns about fraud years later, not in time.'},
 {'type':'p','t':'Preventive controls close the opportunity: segregation of duties, authority limits, supplier screening. Detective controls catch what got past prevention: reconciliations, supervisory review, data analytics, surprise counts. A mature organization uses both, because prevention alone is never complete and detection alone is late.'},
 {'type':'note','t':'Rule: every anti-fraud control is judged by two questions — does it actually close the opportunity, and is its cost below the expected loss?'},
]

en_s2 = [
 {'type':'h','t':'1) Elements of the fraud risk management process'},
 {'type':'table','title':'Element and what is tested',
  'head':['Element','What must exist','What is tested'],
  'rows':[
   ['Fraud risk assessment','A periodic assessment covering schemes and processes','Does it cover all high-exposure processes?'],
   ['Prevention','Segregation, limits, policies, screening','Does it work, or only exist on paper?'],
   ['Detection','Reporting channel, reconciliations, analytics, counts','Does it actually catch cases?'],
   ['Response','A plan, an independent investigation, fixing the control','Is the response fast and independent?'],
   ['Governance','Defined responsibilities and board reporting','Does the board see indicators and outcomes?']]},
 {'type':'h','t':'2) Tone at the top'},
 {'type':'p','t':'Tone is measured by behaviour, not speeches: is the person who hits the numbers by any means rewarded? Is a manager who ignores a warning penalized? Is a complaint against a senior officer handled as seriously as one against a junior? An organization that protects its senior people teaches everyone that fraud is a low-risk trade.'},
 {'type':'h','t':'3) Segregation of duties and authority limits'},
 {'type':'p','t':'Segregation prevents one person from combining execution, recording and approval. The practical test is the system’s role-conflict matrix and the count of actual conflicts. A user who can create a supplier, raise a purchase order, approve it and pay it represents a four-way conflict.'},
 {'type':'table','title':'Examples of role conflicts',
  'head':['First role','Second role','Why it conflicts'],
  'rows':[
   ['Supplier creation','Purchase order approval','A shell supplier can be created and bought from'],
   ['Purchase order','Goods receipt','A fictitious receipt can be recorded'],
   ['Payment','Bank reconciliation','Payments can be made and concealed'],
   ['Payroll preparation','Payroll payment','A ghost employee can be added and paid'],
   ['Employee record change','Promotion approval','Grade and salary can be changed']]},
 {'type':'h','t':'4) Detective controls'},
 {'type':'ul','items':[
   'An independent reporting channel run outside the management line concerned, with confidentiality and protection for the reporter.',
   'Periodic reconciliations between internal records and external sources (bank, supplier, regulator).',
   'Documented supervisory review before approval, not a formal signature.',
   'Periodic data analytics: duplicate invoices, suppliers sharing addresses, round-sum payments, changes to supplier bank details.',
   'Surprise counts and site visits in high-risk locations.',
   'Review of user access changes and temporary grants.']},
 {'type':'h','t':'5) Response and reporting'},
 {'type':'p','t':'When a case is found, the organization needs a response plan: preserve evidence, investigate independently, assess the effect, fix the control, and report to the board (and to authorities where required). The common failure is closing the case by dismissing the employee without fixing the control, so the fraud recurs with someone else.'},
]

en_s3 = [
 {'type':'p','t':'Questions in this area describe a process and ask whether it is adequate. Look for three gaps: is there a fraud risk assessment, do controls close the opportunity, and is there real detection? Then the action is a design recommendation, not blaming individuals.'},
 {'type':'table','title':'Gap and appropriate recommendation',
  'head':['Gap','Recommendation'],
  'rows':[
   ['No fraud risk assessment','An annual assessment covering high-exposure processes'],
   ['Absolute authority for a procurement manager','Segregation + approval limits + exception reporting'],
   ['A reporting channel under the CFO','An independent channel overseen by the audit committee'],
   ['No documented supervisory review','Documented review before approval with a monthly sample'],
   ['Prior cases closed without a fix','Root cause review, design fix and follow-up']]},
 {'type':'p','t':'Numbers persuade management better than description. Count the actual role conflicts, the percentage of reports leading to action, and the average handling time, then compare them with internal or external benchmarks.'},
]

en_s4 = [
 {'type':'p','t':'A services company: 140 users in the ERP, and a paper reporting channel delivered to the HR manager who passes it to the CFO. An access analysis found 37 actual role conflicts, nine of them four-way. Last year: 22 reports, three led to action, average closure time 96 days.'},
 {'type':'table','title':'Position and analysis',
  'head':['Position','Analysis','Decision'],
  'rows':[
   ['Paper channel through HR and the CFO','Neither independent nor secure','An independent electronic channel overseen by the audit committee'],
   ['37 access conflicts','An open opportunity for fraud','Remove conflicts and review quarterly'],
   ['3 of 22 reports led to action','Weak handling','Test handling quality and redesign the process'],
   ['96-day average closure','Delay that destroys confidence','A 30-day limit with automatic escalation']]},
 {'type':'calc','title':'Measurement indicators',
  'lines':[
   ['Users','140'],
   ['Access conflicts found','37'],
   ['Share of users affected by a conflict','26.4%'],
   ['Reports','22'],
   ['Reports leading to action','3 (13.6%)'],
   ['Average closure time','96 days'],
   ['Proposed target','90% of conflicts closed within 60 days, 70% of reports closed within 30 days']]},
 {'type':'p','t':'The integrated recommendation: (1) remove the 37 conflicts in risk order, (2) an independent electronic channel overseen by the audit committee, (3) a handling policy with a time limit and automatic escalation, (4) a quarterly board report with reporting and conflict indicators.'},
 {'type':'note','t':'Note: the auditor does not remove the conflicts; it recommends, management executes, and audit follows up. Remediation is executive work.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Fraud risk management: assess, prevent, detect, respond, govern.',
   'Tone at the top is measured by behaviour and accountability, not speeches.',
   'Segregation is tested with the system role-conflict matrix.',
   'Detection: an independent channel, reconciliations, supervisory review, analytics, surprise counts.',
   'Response: a plan, an independent investigation, fixing the control, reporting to the board.',
   'Closing a case without fixing the control means it recurs.',
   'Indicators are measured in numbers: conflicts, action rate, closure time.']},
 {'type':'note','t':'Common mistakes: a reporting channel under the management concerned; treating a policy as sufficient; closing cases without a design fix; and counting reports rather than judging their quality.'},
]

en_s6 = [
 {'type':'p','t':'Fraud risk management is an integrated process from assessment to organized response. Prevention closes the opportunity, detection catches overrides, and response fixes the design. Internal audit assesses all of it with measurable indicators and recommends design changes.'},
 {'type':'ul','items':[
   'Separating execution, recording and approval is the basis of prevention.',
   'Documented supervisory review is not a formal signature.',
   'The reporting channel must be independent and protected.',
   'Data analytics finds patterns that samples miss.',
   'Numeric indicators make the assessment discussable.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is the fraud risk process assessed?','Five elements: assess, prevent, detect, respond, govern'],
   ['How is segregation tested?','With the role-conflict matrix and the number of actual conflicts'],
   ['Which detective control matters most when culture is weak?','An independent, protected reporting channel'],
   ['What follows a fraud event?','Independent investigation, control fix, board reporting'],
   ['Does the auditor remove conflicts?','No; it recommends, management executes, audit follows up']]},
]

en['mcq'] = [
 {'q':'Which element is missing in an organization that has only a hotline, with no fraud risk assessment and no response structure?',
  'opts':['Governance only',
          'Fraud risk assessment and response, and the wider process',
          'The channel is sufficient',
          'Nothing is missing'],
  'a':1,
  'why':'A channel is one element. The process needs assessment, preventive and detective controls, organized response, governance and reporting.'},
 {'q':'Which situation is a segregation-of-duties conflict?',
  'opts':['An employee receives goods and records the receipt',
          'An employee creates a supplier, approves the order and pays',
          'An employee prepares payroll and a manager reviews it',
          'An employee reconciles the bank and a supervisor reviews it'],
  'a':1,
  'why':'Combining supplier creation, approval and payment allows a shell supplier to be created, bought from and paid without oversight.'},
 {'q':'What is the main purpose of documented supervisory review?',
  'opts':['Speed up work',
          'Detect errors and overrides before approval',
          'Reduce headcount',
          'Replace bank reconciliation'],
  'a':1,
  'why':'Supervisory review is a detective control that catches error or override before commitment. A formal signature removes its value.'},
 {'q':'A reporting channel is delivered to the HR manager and escalated to the CFO. What is the problem?',
  'opts':['No problem',
          'It is neither independent nor protected, and the recipient may be a party to the report',
          'It is only slow',
          'It needs a better form'],
  'a':1,
  'why':'The channel must be independent of the management line concerned and protect the reporter. Routing it through a potentially implicated executive destroys confidence.'},
 {'q':'After a fraud is proven, which action prevents recurrence?',
  'opts':['Dismiss the employee only',
          'Fix the control that allowed the fraud, assess the effect and report to the board',
          'Issue an internal circular',
          'Add more staff'],
  'a':1,
  'why':'Dismissal addresses the person, not the cause. Fixing the design (segregation, limits, detection) is what prevents repetition.'},
 {'q':'Which indicator measures the quality of report handling?',
  'opts':['The number of reports only',
          'The percentage of reports leading to action and the average closure time',
          'The number of pages in the reporting policy',
          'The size of the HR team'],
  'a':1,
  'why':'Volume says nothing about quality. The action rate and closure time measure effectiveness.'},
 {'q':'Which detective control most effectively exposes a shell supplier?',
  'opts':['Staff training',
          'Matching supplier data with employee records and analysing invoice patterns',
          'Raising approval limits',
          'Reducing the number of suppliers'],
  'a':1,
  'why':'Matching and analysis expose duplication, shared addresses and accounts, and invoice patterns, which are the signs of a shell supplier.'},
 {'q':'What is internal audit’s role in fraud risk management?',
  'opts':['Run the process and operate controls',
          'Assess the process, report indicators and assess the adequacy of the response',
          'Remove access conflicts itself',
          'Investigate every report'],
  'a':1,
  'why':'The role is assessment: is the process designed and working? It reports indicators and evaluates the response. Execution, management and investigation belong elsewhere.'},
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

d = {'slug':'c1-10','crumb_ar':'الجزء الأول · القسم د · الموضوع ١٠','crumb_en':'Part 1 · Section D · Topic 10',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-10.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
