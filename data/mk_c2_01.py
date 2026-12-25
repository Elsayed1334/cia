# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أهداف المهمة ونطاقها ومعايير التقييم'
ar['sub'] = ('الجزء الثاني · القسم أ (تخطيط المهمة) — كيف تُصاغ أهداف المهمة من أهداف المنشأة ومخاطرها، '
             'كيف يُحدد النطاق وتُوثّق قيوده، كيف تُختار معايير التقييم الصالحة، وماذا تفعل عند تغيّر الأهداف '
             'أو طلبات أصحاب المصلحة (المعايير 13.1 إلى 13.4).')

ar['tree'] = [
 {'t': 'أهداف المهمة', 'kids': [
   'ماذا نريد أن نعرف؟ ولماذا الآن؟',
   'مرتبطة بأهداف المنشأة وسجل المخاطر',
   'تأكيد أم استشارة',
   'قابلة للقياس والاختبار']},
 {'t': 'النطاق', 'kids': [
   'العمليات والأنظمة والمواقع والفترة',
   'حدود صريحة: ما يدخل وما لا يدخل',
   'قيود النطاق تُوثّق وتُبلَّغ',
   'طلبات أصحاب المصلحة تُدار لا تُقبل تلقائيًا']},
 {'t': 'معايير التقييم', 'kids': [
   'محددة وقابلة للقياس',
   'عملية وقابلة للتطبيق',
   'ذات صلة ومتوافقة مع أهداف المنشأة',
   'تسمح بمقارنة موثوقة']},
 {'t': 'متطلبات موضوعية (Topical Requirements)', 'kids': [
   'متطلبات إلزامية لمواضيع محددة',
   'تُراعى في الأهداف والنطاق والتخطيط',
   'تختلف عن الأدلة الإرشادية']},
 {'t': 'التغييرات في الأهداف والنطاق', 'kids': [
   'من يطلب التغيير ولماذا',
   'أثره على الوقت والموارد والاستنتاج',
   'توثيق وموافقة صاحب القرار',
   'عدم قبول توسع صامت']},
]

s1 = [
 {'type':'p','t':'المهمة تبدأ بجملة واحدة: «نريد أن نعرف…». إذا لم تستطع كتابة هذه الجملة بوضوح، فأنت لم تخطط بعد. هدف المهمة ليس «مراجعة المشتريات»، بل «تقييم مدى فعالية ضوابط المنافسة والاعتماد في مشتريات تتجاوز ٥٠ ألف ريال خلال ٢٠٢٦، مقابل سياسة المشتريات ودليل الصلاحيات».'},
 {'type':'p','t':'ثلاثة عناصر تُبنى معًا: الهدف (ماذا نريد أن نعرف)، والنطاق (أين نبحث وحدود ذلك)، والمعايير (بماذا نحكم). الخلل في أي عنصر يُفسد المهمة: هدف بلا معايير يصبح رأيًا، ونطاق بلا حدود يصبح بحثًا مفتوحًا، ومعايير بلا صلة بالأهداف تنتج نتائج لا تفيد أحدًا.'},
 {'type':'note','t':'قاعدة: كل هدف مهمة يجب أن يُجيب على «لماذا الآن؟» — أي أي خطر أو تغيّر أو طلب من المجلس جعل هذه المهمة أولوية في هذه الفترة.'},
]

s2 = [
 {'type':'h','t':'١) صياغة هدف المهمة'},
 {'type':'p','t':'الهدف الجيد يحدد: النشاط أو العملية، والجانب الذي يُقيَّم (تصميم، فعالية، كفاءة، امتثال)، والفترة، والمعيار المرجعي. ويُصاغ بصيغة قابلة للاختبار: «تقييم مدى فعالية ضوابط… مقابل…». أما الأهداف العامة مثل «مراجعة المخزون» فلا تحدد ما يُقاس ولا كيف يُحكم على النتيجة.'},
 {'type':'p','t':'المعيار 13.3 يطلب أن تُحدد الأهداف بناءً على معلومات من تقييم المخاطر، وأن تُراعى فيها استراتيجية المنشأة وأهدافها، والحوكمة وإدارة المخاطر والرقابة، وشهية المخاطر، والسياسات الداخلية، وتقارير المراجعة السابقة، وعمل مقدمي التأكيد الآخرين، ونوع الخدمة (تأكيد أم استشارة). هذا يعني أن هدف المهمة لا يُكتب في فراغ، بل من قراءة السياق.'},
 {'type':'h','t':'٢) النطاق وحدوده'},
 {'type':'p','t':'النطاق يجيب على: أي عمليات، أي أنظمة، أي مواقع، أي فترة، وأي فروع أو أطراف خارجية. ويكون صريحًا في الاتجاهين: ما يدخل وما لا يدخل. المهمة التي تقول «جميع المشتريات» ثم تكتفي بفرع واحد ليست مهمة واسعة، بل مهمة ناقصة النطاق، وهذا يجب أن يُذكر لا أن يُخفى.'},
 {'type':'table','title':'عناصر النطاق وكيف تُكتب',
  'head':['العنصر','مثال محدد','لماذا يهم'],
  'rows':[
   ['العمليات','المشتريات فوق ٥٠ ألفًا','تحديد ما يُختبر'],
   ['الأنظمة','نظام ERP وحدة المشتريات','تحديد مصدر البيانات'],
   ['المواقع','المركز الرئيسي وفرعان','تحديد التغطية الجغرافية'],
   ['الفترة','١ يناير – ٣٠ سبتمبر ٢٠٢٦','تحديد العينة والاستنتاج'],
   ['الأطراف الخارجية','مقدم خدمة الشحن','حدود الوصول'],
   ['ما لا يدخل','العقود القانونية ومراجعتها','منع توقعات خاطئة']]},
 {'type':'p','t':'قيود النطاق تُدار بثلاث خطوات: تُوثّق كما هي، ويُقدَّر أثرها على الاستنتاج، وتُبلَّغ للمستوى المناسب (المدير التنفيذي للمراجعة والمجلس عند الجسامة). القيد غير الموثق يتحول لاحقًا إلى اتهام للمراجع بأنه لم يرَ ما كان يجب أن يراه.'},
 {'type':'h','t':'٣) معايير التقييم'},
 {'type':'p','t':'المعيار هو المرجع الذي نحكم به: سياسة داخلية، عقد، نظام، معيار مهني، ممارسة سوق، أو هدف أداء معتمد. المعيار الصالح خمسة شروط: محدد، عملي، ذو صلة، متوافق مع أهداف المنشأة، وينتج مقارنة موثوقة. مثال: «يجب اعتماد أمر الشراء من مديرين اثنين فوق ٥٠ ألفًا» معيار محدد وقابل للاختبار؛ «يجب أن تكون المشتريات فعّالة» ليس معيارًا.'},
 {'type':'table','title':'معيار صالح مقابل معيار غير صالح',
  'head':['المعيار','صلاح؟','السبب'],
  'rows':[
   ['اعتماد مزدوج فوق ٥٠ ألفًا (سياسة)','صالح','محدد وقابل للاختبار'],
   ['مطابقة بنكية شهرية (إجراء)','صالح','محدد وله دليل'],
   ['الالتزام بمستوى خدمة ٩٨٪ (عقد)','صالح','قابل للقياس'],
   ['«إدارة مخاطر جيدة»','غير صالح','غير محدد ولا يُقاس'],
   ['«أفضل الممارسات» بلا تعريف','غير صالح','غامض ويختلف تفسيره']]},
 {'type':'p','t':'عندما لا يوجد معيار داخلي، يُتفق مع الإدارة على معيار قبل البدء (سياسة مقترحة، ممارسة سوق، متطلب تنظيمي)، ويُوثَّق الاتفاق. الحكم بلا معيار متفق عليه يفتح باب الجدل حول النتيجة بدلًا من مناقشة الوضع.'},
 {'type':'h','t':'٤) متطلبات موضوعية (Topical Requirements)'},
 {'type':'p','t':'الإطار المهني يتضمن متطلبات إلزامية لمواضيع محددة (Topical Requirements)، تُراعى عند تحديد الأهداف والنطاق والتخطيط. الفرق بينها وبين الأدلة الإرشادية: المتطلبات إلزامية عند تناول الموضوع، والأدلة الإرشادية تشرح كيف. المهمة التي تتناول موضوعًا له متطلبات موضوعية يجب أن تعكسها في الهدف والنطاق، لا أن تتركها للتقدير الشخصي.'},
 {'type':'h','t':'٥) طلبات أصحاب المصلحة والتغييرات'},
 {'type':'p','t':'أثناء المهمة تصل طلبات: «أضف فرعًا»، «ألغِ اختبار الأسعار»، «قدّم التقرير قبل أسبوع». إدارة هذه الطلبات تعني: توثيق الطلب ومن طلبه، تقدير أثره على الوقت والموارد والنطاق والاستنتاج، ثم قرار من صاحب السلطة. التوسع الصامت أو التقليص الصامت كلاهما يفقد المهمة مصداقيتها.'},
]

s3 = [
 {'type':'p','t':'في أسئلة التخطيط، يُعطى طلب مهمة عام، والمطلوب صياغة هدف ونطاق ومعيار. الإجابة الجيدة تذكر ثلاثة أشياء: ما يُقاس، وأين، وبماذا. ثم تُضيف سطرًا عن القيود والوقت.'},
 {'type':'table','title':'طلب عام وصياغته الصحيحة',
  'head':['الطلب','الصياغة الصحيحة'],
  'rows':[
   ['«راجع المشتريات»','تقييم فعالية ضوابط المنافسة والاعتماد للمشتريات فوق ٥٠ ألفًا في ٢٠٢٦ مقابل سياسة المشتريات'],
   ['«تأكد أن الرواتب صحيحة»','تقييم دقة صرف الرواتب مقابل عقود العمل وسجلات الحضور لفترة الربع الثالث'],
   ['«راجع أمن المعلومات»','تقييم فعالية ضوابط الوصول وإدارة التغيير في الأنظمة الحرجة مقابل سياسة أمن المعلومات'],
   ['«شوف المخزون»','تقييم دقة سجلات المخزون مقابل الجرد الفعلي في المستودع الرئيسي']]},
 {'type':'p','t':'احذر سؤالًا متكررًا: «ما أول خطوة عند طلب توسيع النطاق بعد بدء العمل؟» الجواب ليس التنفيذ ولا الرفض، بل تقدير الأثر وعرضه على صاحب القرار ثم التوثيق. القرار قراره، والتوثيق مسؤولية المراجع.'},
]

s4 = [
 {'type':'p','t':'شركة: طلب المدير المالي «مراجعة المشتريات» بعد شكوى من تأخر التوريد. المراجع حدد هدفًا أوليًا: «تقييم فعالية ضوابط الاعتماد والمنافسة». بعد أسبوع طلب مدير المشتريات إضافة مراجعة أسعار السوق، وطلب المدير المالي تقديم التقرير قبل ١٠ أيام، وتبيّن أن نظام المشتريات لا يحتفظ بسجل عروض الأسعار قبل ٢٠٢٥.'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','التحليل','القرار'],
  'rows':[
   ['هدف عام في البداية','لا يُقاس ولا يُختبر','صياغة هدف محدد بمعيار وسياسة وفترة'],
   ['طلب إضافة مراجعة أسعار السوق','توسيع نطاق','تقدير الأثر وعرضه ثم قرار موثق'],
   ['طلب تقديم التقرير قبل ١٠ أيام','تقليص وقت','تحديد ما سيُحذف وأثره على التغطية'],
   ['غياب سجل عروض قبل ٢٠٢٥','قيد بيانات','تحديد الفترة المتاحة وتوثيق القيد']]},
 {'type':'calc','title':'أثر التغييرات على المهمة',
  'lines':[
   ['الخطة الأصلية','١٨٠ ساعة'],
   ['إضافة مراجعة أسعار السوق','+٤٠ ساعة'],
   ['تقديم التقرير ١٠ أيام','−٣٠ ساعة متاحة'],
   ['قيد البيانات (فترة أقصر)','−١٠ ساعات اختبار'],
   ['الصافي بعد التغييرات','١٨٠ ساعة'],
   ['لكن التغطية تنخفض','من ١٠٠٪ إلى ٧٨٪ من النطاق الأصلي'],
   ['القرار','قبول الإضافة وتأجيل جزء من اختبار الامتثال، بتوثيق وإبلاغ']]},
 {'type':'note','t':'لاحظ أن الأرقام لا تُجمع فقط: التغييرات تُقارن بالتغطية. مهمة بنفس الساعات لكن بتغطية أقل تحتاج قرارًا صريحًا لا صمتًا.'},
]

s5 = [
 {'type':'ul','items':[
   'الهدف يجيب: ماذا نريد أن نعرف، ولماذا الآن.',
   'النطاق يحدد العمليات والأنظمة والمواقع والفترة وما لا يدخل.',
   'قيود النطاق تُوثّق وتُقدَّر وتُبلَّغ.',
   'المعيار الصالح: محدد، عملي، ذو صلة، متوافق، ينتج مقارنة موثوقة.',
   'متطلبات موضوعية إلزامية عند تناول الموضوع.',
   'تغيير الأهداف أو النطاق يحتاج تقدير أثر وقرارًا موثقًا.',
   'لا توسع صامت ولا تقليص صامت.']},
 {'type':'note','t':'أخطاء شائعة: هدف عام بلا معيار؛ نطاق مفتوح بلا فترة؛ قبول توسيع الطلب شفهيًا؛ وعدم توثيق قيود البيانات.'},
]

s6 = [
 {'type':'p','t':'تخطيط المهمة يبدأ بأهداف محددة قابلة للاختبار، ونطاق صريح الحدود، ومعايير تقييم صالحة. تُراعى متطلبات الموضوع وتُدار طلبات التغيير بأثر مقدَّر وقرار موثق، فلا تتوسع المهمة أو تتقلص بصمت.'},
 {'type':'ul','items':[
   'الهدف المحدد يذكر الجانب الذي يُقيَّم والمعيار والفترة.',
   'النطاق يذكر ما لا يدخل كما يذكر ما يدخل.',
   'المعيار غير المحدد يفتح جدلًا بدل نتيجة.',
   'التغيير يحتاج تقدير أثر وقرارًا.',
   'التوثيق يحمي المهمة والمراجع.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُصاغ الأهداف؟','نشاط + جانب يُقيَّم + فترة + معيار (13.3)'],
   ['ما شروط المعيار الصالح؟','محدد، عملي، ذو صلة، متوافق، ينتج مقارنة موثوقة (13.4)'],
   ['ماذا لو لم يوجد معيار؟','الاتفاق على معيار قبل البدء وتوثيقه'],
   ['ماذا لو طُلب توسيع النطاق؟','تقدير أثر وعرضه على صاحب القرار وتوثيق القرار'],
   ['ماذا لو قُيّد الوصول أو البيانات؟','توثيق القيد وأثره وإبلاغ المستوى المناسب']]},
]

ar['mcq'] = [
 {'q':'أي صياغة تمثل هدف مهمة صالحًا؟',
  'opts':['مراجعة المشتريات',
          'تقييم فعالية ضوابط الاعتماد والمنافسة للمشتريات فوق ٥٠ ألفًا في ٢٠٢٦ مقابل سياسة المشتريات',
          'التأكد من أن المشتريات جيدة',
          'فحص كل أوامر الشراء'],
  'a':1,
  'why':'الهدف الصالح يحدد الجانب الذي يُقيَّم والفترة والمعيار. العبارات العامة لا تحدد ما يُقاس ولا كيف يُحكم على النتيجة.'},
 {'q':'أي معيار تقييم يُعد غير صالح؟',
  'opts':['اعتماد مزدوج فوق حد محدد في السياسة',
          'مستوى خدمة ٩٨٪ في العقد',
          '«إدارة مخاطر جيدة» بلا تعريف',
          'مطابقة بنكية شهرية حسب الإجراء'],
  'a':2,
  'why':'المعيار يجب أن يكون محددًا وقابلًا للاختبار. «إدارة مخاطر جيدة» غامضة وتفسيرها يختلف، فلا تنتج مقارنة موثوقة.'},
 {'q':'طلب مدير المشتريات إضافة مراجعة أسعار السوق بعد بدء المهمة. ما الإجراء الصحيح؟',
  'opts':['التنفيذ الفوري لتجنب الخلاف',
          'تقدير الأثر على الوقت والموارد والنطاق وعرضه على صاحب القرار ثم التوثيق',
          'رفض كل تغيير',
          'تأجيل الطلب للسنة القادمة بلا إبلاغ'],
  'a':1,
  'why':'إدارة التغيير تعني تقدير الأثر وقرارًا موثقًا. التنفيذ الفوري يستهلك الخطة، والرفض المطلق يهمل حاجة مشروعة.'},
 {'q':'ما الفرق بين متطلبات موضوعية والأدلة الإرشادية؟',
  'opts':['لا فرق',
          'المتطلبات إلزامية عند تناول الموضوع، والأدلة تشرح كيفية التطبيق',
          'الأدلة إلزامية والمتطلبات اختيارية',
          'المتطلبات تخص المراجعة الخارجية فقط'],
  'a':1,
  'why':'متطلبات الموضوع جزء إلزامي من الإطار المهني عند تناول موضوع معني، بينما الأدلة الإرشادية تشرح التطبيق ولا تضيف إلزامًا.'},
 {'q':'لماذا يجب أن يذكر النطاق ما لا يدخل فيه؟',
  'opts':['لتقصير التقرير',
          'لمنع التوقعات الخاطئة وتحديد المسؤولية بوضوح',
          'لأن المعايير تمنع النطاق الواسع',
          'لتقليل عدد الأسئلة'],
  'a':1,
  'why':'ذكر الاستثناءات يوضح ما لم يُفحص، فيمنع توقع تغطية غير موجودة ويحمي مصداقية الاستنتاج.'},
 {'q':'نطاق المهمة يشمل «جميع الفروع» لكن الوصول متاح لفرعين فقط. ما التصرف الصحيح؟',
  'opts':['تعديل النطاق بصمت إلى فرعين',
          'توثيق القيد وأثره وإبلاغ المستوى المناسب قبل الاستنتاج',
          'إلغاء المهمة',
          'توسيع العينة في الفرعين'],
  'a':1,
  'why':'قيود النطاق تُوثّق وتُبلَّغ، لأن الاستنتاج سيغطي جزءًا فقط. التعديل الصامت يجعل التقرير يوحي بتغطية غير حقيقية.'},
 {'q':'ما الذي يحدد «لماذا الآن» في هدف المهمة؟',
  'opts':['عدد ساعات الفريق',
          'المخاطر أو التغيرات أو طلبات المجلس التي تجعل المهمة أولوية',
          'رغبة الإدارة في تقرير سريع',
          'توفر ميزانية المهمة'],
  'a':1,
  'why':'توقيت المهمة يُبرَّر بالمخاطر والتغيرات والأحداث وطلبات المجلس، لا بالتوفر الداخلي للموارد.'},
 {'q':'ما أول خطوة عند عدم وجود معيار داخلي مناسب؟',
  'opts':['الحكم بالخبرة الشخصية',
          'الاتفاق على معيار مقبول قبل البدء وتوثيقه',
          'تأجيل المهمة',
          'استخدام معيار من مهمة أخرى'],
  'a':1,
  'why':'الحكم بلا معيار متفق عليه يحول النتيجة إلى جدل. الاتفاق المسبق على معيار (سياسة، عقد، متطلب نظامي، ممارسة سوق) هو الحل.'},
]

en = {}
en['title'] = 'Engagement objectives, scope and evaluation criteria'
en['sub'] = ('Part 2 · Section A (Engagement Planning) — how objectives are drawn from the organization’s objectives '
             'and risks, how scope is defined and its limitations documented, how valid evaluation criteria are chosen, '
             'and what to do when objectives change or stakeholders make requests (Standards 13.1 to 13.4).')

en['tree'] = [
 {'t': 'Engagement objectives', 'kids': [
   'What do we want to know, and why now?',
   'Tied to organizational objectives and the risk register',
   'Assurance or advisory',
   'Testable and measurable']},
 {'t': 'Scope', 'kids': [
   'Processes, systems, locations and period',
   'Explicit boundaries: what is in and what is out',
   'Limitations documented and reported',
   'Stakeholder requests managed, not accepted automatically']},
 {'t': 'Evaluation criteria', 'kids': [
   'Specific and measurable',
   'Practical and applicable',
   'Relevant and aligned with objectives',
   'Allow a reliable comparison']},
 {'t': 'Topical Requirements', 'kids': [
   'Mandatory requirements for specific topics',
   'Considered in objectives, scope and planning',
   'Different from Global Guidance']},
 {'t': 'Changes in objectives and scope', 'kids': [
   'Who requested the change and why',
   'Effect on time, resources and conclusion',
   'Documented and approved by the decision owner',
   'No silent expansion']},
]

en_s1 = [
 {'type':'p','t':'An engagement starts with one sentence: “we want to know…”. If you cannot write that sentence clearly, you have not planned yet. The objective is not “review procurement” but “assess the effectiveness of competition and approval controls for purchases above SAR 50,000 during 2026, against the procurement policy and the authority matrix”.'},
 {'type':'p','t':'Three elements are built together: the objective (what we want to know), the scope (where we look and its limits) and the criteria (how we judge). A flaw in any of them ruins the engagement: an objective without criteria becomes an opinion, scope without limits becomes open research, and criteria unrelated to the objectives produce results nobody can use.'},
 {'type':'note','t':'Rule: every objective must answer “why now?” — which risk, change or board request made this engagement a priority this period.'},
]

en_s2 = [
 {'type':'h','t':'1) Writing the engagement objective'},
 {'type':'p','t':'A good objective states the activity, the aspect assessed (design, effectiveness, efficiency, compliance), the period, and the reference criteria. It is phrased testably: “assess the effectiveness of controls for… against…”. General aims such as “review inventory” do not say what is measured or how the result is judged.'},
 {'type':'p','t':'Standard 13.3 requires objectives to be set from risk assessment information and to consider the organization’s strategy and objectives, governance, risk management and control, risk appetite, internal policies, prior audit reports, the work of other assurance providers, and whether the service is assurance or advisory. The objective is therefore written from context, not in a vacuum.'},
 {'type':'h','t':'2) Scope and its limits'},
 {'type':'p','t':'Scope answers: which processes, which systems, which locations, which period, and which branches or third parties. It is explicit in both directions: what is in and what is out. An engagement that says “all procurement” but covers one branch is not broad, it is under-scoped, and that must be stated rather than hidden.'},
 {'type':'table','title':'Scope elements and how to write them',
  'head':['Element','Specific example','Why it matters'],
  'rows':[
   ['Processes','Purchases above SAR 50,000','Defines what is tested'],
   ['Systems','ERP procurement module','Defines the data source'],
   ['Locations','Head office and two branches','Defines geographic coverage'],
   ['Period','1 January – 30 September 2026','Defines sampling and conclusion'],
   ['Third parties','The shipping provider','Defines access limits'],
   ['Out of scope','Legal review of contracts','Prevents false expectations']]},
 {'type':'p','t':'Scope limitations are handled in three steps: documented as they are, their effect on the conclusion estimated, and reported to the appropriate level (the CAE, and the board where significant). An undocumented limitation later becomes an accusation that the auditor failed to see what should have been seen.'},
 {'type':'h','t':'3) Evaluation criteria'},
 {'type':'p','t':'Criteria are the reference for judgement: an internal policy, a contract, a regulation, a professional standard, market practice, or an approved performance target. Valid criteria meet five conditions: specific, practical, relevant, aligned with the organization’s objectives, and producing a reliable comparison. “A purchase order above SAR 50,000 must have two approvals” is specific and testable; “procurement should be effective” is not a criterion.'},
 {'type':'table','title':'Valid versus invalid criteria',
  'head':['Criterion','Valid?','Reason'],
  'rows':[
   ['Dual approval above SAR 50,000 (policy)','Valid','Specific and testable'],
   ['Monthly bank reconciliation (procedure)','Valid','Specific and evidenced'],
   ['98% service level (contract)','Valid','Measurable'],
   ['“Good risk management”','Invalid','Neither specific nor measurable'],
   ['“Best practice” undefined','Invalid','Ambiguous and interpreted differently']]},
 {'type':'p','t':'Where no internal criterion exists, one is agreed with management before the work starts (a proposed policy, market practice, a regulatory requirement) and the agreement is documented. Judging without agreed criteria opens an argument about the conclusion instead of a discussion about the condition.'},
 {'type':'h','t':'4) Topical Requirements'},
 {'type':'p','t':'The professional framework includes mandatory requirements for specific topics (Topical Requirements), to be considered when setting objectives, scope and planning. The difference from Global Guidance is that requirements are mandatory when the topic is addressed, while guidance explains how. An engagement covering a topic with topical requirements must reflect them in its objective and scope rather than leaving them to personal judgement.'},
 {'type':'h','t':'5) Stakeholder requests and changes'},
 {'type':'p','t':'Requests arrive during the engagement: “add a branch”, “drop the price testing”, “issue the report a week early”. Managing them means documenting the request and who made it, estimating the effect on time, resources, scope and conclusion, then a decision by the authority. Silent expansion and silent reduction both destroy credibility.'},
]

en_s3 = [
 {'type':'p','t':'Planning questions give a general request and ask for an objective, scope and criteria. A good answer states three things: what is measured, where, and against what. Then it adds a line on limitations and timing.'},
 {'type':'table','title':'A general request and its correct phrasing',
  'head':['Request','Correct phrasing'],
  'rows':[
   ['“Review procurement”','Assess the effectiveness of competition and approval controls for purchases above SAR 50,000 in 2026 against the procurement policy'],
   ['“Make sure payroll is right”','Assess the accuracy of payroll payments against employment contracts and attendance records for Q3'],
   ['“Review information security”','Assess the effectiveness of access and change management controls in critical systems against the information security policy'],
   ['“Look at inventory”','Assess the accuracy of inventory records against the physical count at the main warehouse']]},
 {'type':'p','t':'Watch for a common question: what is the first step when scope expansion is requested mid-engagement? Not execution and not refusal, but estimating the effect and presenting it to the decision owner, then documenting the decision. The decision is theirs; the documentation is the auditor’s.'},
]

en_s4 = [
 {'type':'p','t':'A company: the CFO asks for a “review of procurement” after a supplier-delay complaint. The auditor sets an initial objective: “assess the effectiveness of approval and competition controls”. A week later the procurement manager asks to add market price testing, the CFO asks for the report ten days early, and it turns out the procurement system keeps no quotation records before 2025.'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['A general objective at the start','Cannot be measured or tested','Write a specific objective with criteria and period'],
   ['Request to add market price testing','Scope expansion','Estimate the effect, present it, then document the decision'],
   ['Request to report ten days early','Time reduction','Identify what will be dropped and its coverage effect'],
   ['No quotation records before 2025','A data limitation','Define the available period and document the limitation']]},
 {'type':'calc','title':'The effect of the changes on the engagement',
  'lines':[
   ['Original plan','180 hours'],
   ['Adding market price testing','+40 hours'],
   ['Reporting ten days early','−30 hours available'],
   ['Data limitation (shorter period)','−10 hours of testing'],
   ['Net after the changes','180 hours'],
   ['But coverage falls','From 100% to 78% of the original scope'],
   ['Decision','Accept the addition, defer part of the compliance testing, document and report']]},
 {'type':'note','t':'Note that the numbers do not simply add: the changes are compared with coverage. An engagement with the same hours but lower coverage needs an explicit decision, not silence.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The objective answers what we want to know and why now.',
   'Scope defines processes, systems, locations, period and what is out.',
   'Limitations are documented, assessed and reported.',
   'Valid criteria: specific, practical, relevant, aligned, reliable comparison.',
   'Topical Requirements are mandatory where the topic applies.',
   'Changes need an estimated effect and a documented decision.',
   'No silent expansion and no silent reduction.']},
 {'type':'note','t':'Common mistakes: a general objective without criteria; open scope without a period; accepting an expansion verbally; and failing to document data limitations.'},
]

en_s6 = [
 {'type':'p','t':'Planning starts with specific, testable objectives, explicitly bounded scope and valid criteria. Topical requirements are considered and change requests are managed with an estimated effect and a documented decision, so the engagement neither expands nor shrinks in silence.'},
 {'type':'ul','items':[
   'A specific objective names the aspect, the criteria and the period.',
   'Scope states what is out as well as what is in.',
   'Undefined criteria open an argument instead of a result.',
   'A change needs an effect estimate and a decision.',
   'Documentation protects both the engagement and the auditor.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How are objectives written?','Activity + aspect assessed + period + criteria (13.3)'],
   ['What makes criteria valid?','Specific, practical, relevant, aligned, reliable comparison (13.4)'],
   ['What if no criterion exists?','Agree one before starting and document it'],
   ['What if scope expansion is requested?','Estimate the effect, present it, document the decision'],
   ['What if access or data is restricted?','Document the limitation, its effect, and report it']]},
]

en['mcq'] = [
 {'q':'Which phrasing is a valid engagement objective?',
  'opts':['Review procurement',
          'Assess the effectiveness of approval and competition controls for purchases above SAR 50,000 in 2026 against the procurement policy',
          'Make sure procurement is good',
          'Examine every purchase order'],
  'a':1,
  'why':'A valid objective states the aspect assessed, the period and the criteria. General statements say neither what is measured nor how the result is judged.'},
 {'q':'Which evaluation criterion is invalid?',
  'opts':['Dual approval above a policy threshold',
          'A 98% service level in a contract',
          '“Good risk management” with no definition',
          'A monthly bank reconciliation per procedure'],
  'a':2,
  'why':'Criteria must be specific and testable. “Good risk management” is ambiguous, interpreted differently, and produces no reliable comparison.'},
 {'q':'The procurement manager asks to add market price testing after the engagement started. What is correct?',
  'opts':['Do it immediately to avoid conflict',
          'Estimate the effect on time, resources and scope, present it to the decision owner, then document',
          'Refuse every change',
          'Defer the request to next year without telling anyone'],
  'a':1,
  'why':'Change management means estimating the effect and recording a decision. Immediate execution consumes the plan, and blanket refusal ignores a legitimate need.'},
 {'q':'What distinguishes Topical Requirements from Global Guidance?',
  'opts':['Nothing',
          'Topical Requirements are mandatory when the topic is addressed; guidance explains application',
          'Guidance is mandatory and requirements optional',
          'Requirements apply only to external audit'],
  'a':1,
  'why':'Topical requirements are a mandatory part of the framework for the topics they cover, while guidance explains application without adding obligation.'},
 {'q':'Why should scope state what is excluded?',
  'opts':['To shorten the report',
          'To prevent false expectations and define responsibility clearly',
          'Because the Standards prohibit broad scope',
          'To reduce the number of questions'],
  'a':1,
  'why':'Stating exclusions clarifies what was not examined, preventing an assumption of coverage that does not exist and protecting the conclusion’s credibility.'},
 {'q':'Scope says “all branches” but access is available for two. What is the right response?',
  'opts':['Silently narrow the scope to two',
          'Document the limitation and its effect and report it before concluding',
          'Cancel the engagement',
          'Expand the sample within the two branches'],
  'a':1,
  'why':'Scope limitations are documented and reported because the conclusion will cover only part of the scope. A silent change implies coverage that does not exist.'},
 {'q':'What establishes the “why now” of an engagement objective?',
  'opts':['The team’s available hours',
          'The risks, changes or board requests that make it a priority',
          'Management’s wish for a quick report',
          'The engagement budget'],
  'a':1,
  'why':'Timing is justified by risk, change, events and board requests, not by internal resource availability.'},
 {'q':'What is the first step when no suitable internal criterion exists?',
  'opts':['Judge from personal experience',
          'Agree an acceptable criterion before starting and document it',
          'Postpone the engagement',
          'Borrow a criterion from another engagement'],
  'a':1,
  'why':'Judging without agreed criteria turns the result into a dispute. Agreeing a criterion in advance (policy, contract, regulation, market practice) is the answer.'},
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

d = {'slug':'c2-01','crumb_ar':'الجزء الثاني · القسم أ · الموضوع ١','crumb_en':'Part 2 · Section A · Topic 1',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-01.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
