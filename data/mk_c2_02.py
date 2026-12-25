# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'تقييم مخاطر النشاط محل المراجعة'
ar['sub'] = ('الجزء الثاني · القسم أ — كيف يُبنى تقييم مخاطر تفصيلي للعملية تحت المراجعة، مخاطر العمليات الشائعة، '
             'مخاطر تقنية المعلومات والأمن السيبراني والاستمرارية، أثر الهيكل والثقافة والتغيير، '
             'واختيار منهج المهمة (تقليدي، رشيق، متكامل، عن بُعد) وإدارة المشروع.')

ar['tree'] = [
 {'t': 'من المخاطر العامة إلى مخاطر العملية', 'kids': [
   'ربط المخاطر بأهداف العملية',
   'تحديد مصادر الخطر: أفراد، عمليات، أنظمة، أطراف خارجية',
   'تصنيف: مالي، تشغيلي، امتثال، تقني، سمعة',
   'ترتيب بالأثر والاحتمال']},
 {'t': 'مخاطر العمليات الشائعة', 'kids': [
   'المشتريات والمدفوعات',
   'المخزون وإدارة الأصول',
   'سلسلة التوريد والأطراف الخارجية',
   'الإيرادات والذمم',
   'الرواتب والموارد البشرية']},
 {'t': 'المخاطر التقنية والاستمرارية', 'kids': [
   'الوصول والصلاحيات',
   'إدارة التغيير',
   'الأمن السيبراني والخصوصية',
   'النسخ الاحتياطي والاستعادة',
   'تحليل أثر الأعمال']},
 {'t': 'أثر الهيكل والثقافة والتغيير', 'kids': [
   'مركزي مقابل لامركزي',
   'مسطح مقابل تقليدي',
   'حضوري مقابل عن بُعد',
   'تغيير الأفراد والأنظمة والعمليات']},
 {'t': 'منهج المهمة', 'kids': [
   'تقليدي (خطة ثم تنفيذ)',
   'رشيق (دورات قصيرة)',
   'متكامل (مع خبراء وبيانات)',
   'عن بُعد',
   'إدارة المشروع: نطاق، وقت، مخاطر، تواصل']},
]

s1 = [
 {'type':'p','t':'تقييم المخاطر في المهمة ليس نسخًا من سجل مخاطر المنشأة، بل قراءة تفصيلية لهذه العملية: أين يمكن أن تفشل؟ ما الذي يمنعها من الفشل؟ وما الذي يخبرنا أنها تعمل اليوم؟ الفرق بين تقييم عام وتقييم تفصيلي هو الفرق بين «المشتريات بها مخاطر» و«اعتماد أمر الشراء فوق ٥٠ ألفًا يتم بتوقيع واحد في ١٠٪ من الحالات، لأن النظام لا يفرض الاعتماد الثاني».'},
 {'type':'p','t':'الترتيب الصحيح: ابدأ من أهداف العملية، ثم المخاطر التي تهددها، ثم الضوابط التي تخففها، ثم الأدلة التي تُثبت عملها. لو بدأت من الضوابط، فستنتهي بمهمة تفحص إجراءات موجودة دون أن تعرف هل تعالج أهم المخاطر أصلًا.'},
 {'type':'note','t':'قاعدة: التقييم التفصيلي ينتج قائمة مخاطر مرتبة، ولكل مخاطرة: مصدرها، أثرها، الضابط المقابل، ودليل الاختبار. أي مخاطرة بلا ضابط ودليل اختبار هي أول ما يجب أن يُختبر.'},
]

s2 = [
 {'type':'h','t':'١) خطوات التقييم التفصيلي'},
 {'type':'ol','items':[
   'فهم العملية: المدخلات، الخطوات، المخرجات، الأنظمة، الأفراد، الأطراف الخارجية.',
   'تحديد أهداف العملية ومعايير نجاحها.',
   'توليد المخاطر لكل خطوة (خطأ، تأخير، تجاوز، احتيال، انقطاع، فقدان بيانات).',
   'تقييم الأثر والاحتمال وربطها بالشهية.',
   'تحديد الضوابط القائمة وتقييم تصميمها.',
   'تحديد ما يحتاج اختبارًا (ضوابط حرجة) وما يكفي فيه التحليل.',
   'صياغة برنامج العمل بناء على ذلك.']},
 {'type':'h','t':'٢) مخاطر العمليات الشائعة وما يرافقها'},
 {'type':'table','title':'العملية، المخاطر الرئيسية، والضابط المتوقع',
  'head':['العملية','المخاطر','الضابط المتوقع'],
  'rows':[
   ['المشتريات والمدفوعات','مورد صوري، تجاوز اعتماد، أسعار مضخمة','فصل مهام، اعتماد مزدوج، مطابقة ثلاثة اتجاهات'],
   ['المخزون','سرقة، شطب وهمي، فروق جرد','جرد دوري مفاجئ، فصل الاستلام عن التسجيل'],
   ['سلسلة التوريد','اعتماد على مورد واحد، انقطاع','بديل معتمد، تقييم مخاطر الموردين'],
   ['الإيرادات والذمم','إيراد مبكر، إيراد وهمي، ديون معدومة','مطابقة الإيراد بالتحصيل، اعتماد إشعارات الدائن'],
   ['الرواتب','موظف وهمي، ساعات مضاعفة','مطابقة ملف الموظف، اعتماد مستقل للتغييرات'],
   ['الأصول الثابتة','أصول غير موجودة، إهلاك خاطئ','جرد سنوي، سجل أصول مربوط بالشراء']]},
 {'type':'p','t':'لاحظ أن كل صف يجمع ثلاث معلومات: الخطر، والضابط، والدليل المطلوب. هذا هو شكل ورقة العمل التي تنتج من التقييم، وليس قائمة مخاطر مجردة.'},
 {'type':'h','t':'٣) مخاطر تقنية المعلومات والأمن السيبراني والاستمرارية'},
 {'type':'p','t':'في كل مهمة تقريبًا صار الجزء التقني جوهريًا: من يملك صلاحية الوصول؟ كيف تُدار التغييرات على النظام؟ هل البيانات محمية أثناء النقل والتخزين؟ هل يوجد نسخ احتياطي مُختبر فعليًا؟ هذه الأسئلة لا تُترك لتقييم تقني منفصل، بل تُدمج في تقييم العملية لأن الخطر التقني يصبح خطرًا تشغيليًا مباشرًا.'},
 {'type':'table','title':'أسئلة تقنية يجب أن تُجاب في التقييم',
  'head':['المجال','السؤال','الدليل المطلوب'],
  'rows':[
   ['الوصول','من يستطيع تعديل بيانات الموردين؟','تقرير صلاحيات + سجل تغييرات'],
   ['إدارة التغيير','هل تُختبر التغييرات قبل النشر؟','تذاكر تغيير وموافقات'],
   ['الأمن السيبراني','هل يوجد كشف ومراقبة للحوادث؟','سجلات تنبيهات واستجابة'],
   ['الخصوصية','هل تُحدد البيانات الشخصية وتحميتها؟','سجل معالجة وسياسات'],
   ['النسخ الاحتياطي','هل جُرّبت الاستعادة؟','تقرير اختبار استعادة'],
   ['الاستمرارية','هل يوجد تحليل أثر أعمال محدث؟','تحليل أثر وخطة استمرارية']]},
 {'type':'h','t':'٤) أثر الهيكل والثقافة والتغيير'},
 {'type':'p','t':'الهيكل يغيّر توزيع المخاطر: منشأة لامركزية تحتاج ضوابط مركزية للموافقات والبيانات؛ ومنشأة مسطحة تحتاج وضوحًا أكبر في الصلاحيات لأن الطبقات الوسيطة أقل. والعمل عن بُعد يزيد مخاطر الوصول والرقابة الإشرافية ويقلل الملاحظة المباشرة.'},
 {'type':'p','t':'الثقافة تؤثر في التقييم أيضًا: إدارة تُبلغ عن الأخطاء وتصلحها تحتاج اختبارًا أقل تركيزًا على الإخفاء؛ وإدارة تعاقب من يبلغ تحتاج تركيزًا أكبر على القنوات المستقلة. وتغيير الأفراد أو الأنظمة أو العمليات في الفترة المشمولة يرفع احتمال الخطأ ويستدعي توسيع الاختبار حول فترة التغيير.'},
 {'type':'h','t':'٥) اختيار منهج المهمة وإدارة المشروع'},
 {'type':'table','title':'المنهج ومتى يُختار',
  'head':['المنهج','متى يُستخدم','الأثر'],
  'rows':[
   ['تقليدي','نطاق ثابت ومخاطر معروفة','خطة تفصيلية مسبقة'],
   ['رشيق','نطاق متغير وسرعة مطلوبة','دورات قصيرة وتسليمات متتابعة'],
   ['متكامل','الحاجة لخبراء بيانات أو تقنية','فريق مختلط وأدوات تحليل'],
   ['عن بُعد','مواقع متعددة أو قيود تنقل','اعتماد أكبر على الأدلة الرقمية']]},
 {'type':'p','t':'إدارة المشروع جزء من التخطيط: نطاق واضح، جدول زمني، مسؤوليات، إدارة مخاطر المهمة نفسها (تأخر البيانات، غياب الأشخاص)، وقناة تواصل مع الإدارة. المهمة التي تُدار بلا جدول تنتهي بتأخير يُبرَّر لاحقًا، وتقرير يُقرأ على عجل.'},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُعطى وصف عملية ويُطلب تحديد المخاطر أو الإجراء. الترتيب: ما هدف العملية؟ ما الخطوات؟ أين يمكن أن تفشل؟ ما الضابط؟ وهل هناك دليل يثبت عمله؟ الإجابة الناقصة عادةً هي التي تذكر المخاطرة بلا ضابط أو الضابط بلا دليل.'},
 {'type':'table','title':'إشارة في الوصف وما تعنيه',
  'head':['الإشارة','ما تعنيه'],
  'rows':[
   ['«النظام لا يمنع…»','فجوة في ضابط آلي: احتمال تجاوز'],
   ['«الموظف نفسه يعتمد ويصرف»','تعارض أدوار'],
   ['«التغييرات لا تُختبر»','خطر تغيير غير مراقب'],
   ['«لا يوجد بديل للمورد»','مخاطر تركّز واستمرارية'],
   ['«جرد سنوي متأخر»','مخاطر دقة المخزون'],
   ['«إدارة جديدة للقسم»','ارتفاع مخاطر التغيير']]},
]

s4 = [
 {'type':'p','t':'شركة توزيع: عملية الشراء إلى الدفع تمر بثلاثة أنظمة غير متكاملة، والاعتماد فوق ١٠٠ ألف بيد مدير المشتريات وحده، ولا يوجد بديل معتمد لأهم موردين، والجرد السنوي تأخر ٤ أشهر، ومدير العمليات جديد منذ ٦ أسابيع.'},
 {'type':'table','title':'المخاطرة والضابط والفجوة',
  'head':['المخاطرة','الضابط القائم','الفجوة'],
  'rows':[
   ['تجاوز الاعتماد','اعتماد إداري واحد','غياب الاعتماد المزدوج وحدود واضحة'],
   ['خطأ في البيانات بين الأنظمة','مطابقة يدوية شهرية','لا تكامل ولا مطابقة آلية'],
   ['انقطاع التوريد','لا بديل معتمد','غياب خطة بديلة'],
   ['دقة المخزون','جرد سنوي متأخر','فترة بلا تحقق'],
   ['تغيير القيادة','تسليم غير موثق','غياب مراجعة تسليم المهام']]},
 {'type':'calc','title':'ترتيب المخاطر بالأثر والاحتمال',
  'lines':[
   ['تجاوز الاعتماد: احتمال ٤٠٪ × أثر ٢ مليون','٨٠٠٬٠٠٠'],
   ['خطأ بيانات: ٣٠٪ × ١٫٢ مليون','٣٦٠٬٠٠٠'],
   ['انقطاع مورد: ٢٠٪ × ٣ ملايين','٦٠٠٬٠٠٠'],
   ['دقة مخزون: ٥٠٪ × ٥٠٠ ألف','٢٥٠٬٠٠٠'],
   ['تغيير قيادة: ٣٥٪ × ٤٠٠ ألف','١٤٠٬٠٠٠'],
   ['الترتيب','تجاوز الاعتماد ثم انقطاع المورد ثم خطأ البيانات']]},
 {'type':'p','t':'الخطة تتبع الترتيب: اختبار الاعتماد أولًا (كل الحالات فوق الحد)، ثم تقييم بديل المورد، ثم مطابقة البيانات بين الأنظمة. الجرد يُدرج كاختبار مساند لا كأولوية أولى، لأن أثره المتوقع أقل.'},
 {'type':'note','t':'لاحظ أن الترتيب مبني على رقم، لا على سهولة الاختبار ولا على طلب الإدارة. هذا ما يميز تقييم المخاطر عن توزيع الرغبات.'},
]

s5 = [
 {'type':'ul','items':[
   'التقييم التفصيلي يبدأ من أهداف العملية لا من الضوابط.',
   'لكل مخاطرة: مصدر، أثر، ضابط، دليل اختبار.',
   'مخاطر العمليات الشائعة: مشتريات، مخزون، توريد، إيراد، رواتب، أصول.',
   'التقني جزء من المخاطر التشغيلية: وصول، تغيير، سيبراني، نسخ احتياطي، استمرارية.',
   'الهيكل والثقافة والتغيير تغيّر شدة المخاطر.',
   'المنهج يُختار حسب النطاق والمخاطر والموارد.',
   'إدارة المشروع جزء من التخطيط لا رفاهية.']},
 {'type':'note','t':'أخطاء شائعة: نسخ سجل المخاطر العام؛ إغفال الجانب التقني؛ ترتيب المهام بسهولة التنفيذ؛ وعدم ربط التغيير في القيادة أو الأنظمة بمخاطر أعلى.'},
]

s6 = [
 {'type':'p','t':'تقييم المخاطر التفصيلي يحوّل سجل المخاطر إلى خطة عمل: مخاطر مرتبة، ضوابط محددة، وأدلة مطلوبة. ويشمل العمليات والتقنية والاستمرارية وأثر الهيكل والثقافة والتغيير، ثم يختار منهجًا مناسبًا ويدير المهمة كمشروع.'},
 {'type':'ul','items':[
   'الأهداف أولًا ثم المخاطر ثم الضوابط.',
   'الترتيب بالأثر × الاحتمال.',
   'التقنية ليست ملحقًا.',
   'التغيير يرفع المخاطر حول فترته.',
   'المنهج يتبع طبيعة المهمة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['من أين يبدأ التقييم؟','من أهداف العملية وخطواتها'],
   ['كيف تُرتب المخاطر؟','الأثر × الاحتمال مقابل الشهية'],
   ['ما الذي يُختبر أولًا؟','المخاطرة الأعلى بلا ضابط فعّال'],
   ['ماذا لو كان النظام غير متكامل؟','مخاطر بيانات: مطابقة وتكامل'],
   ['كيف يُختار المنهج؟','حسب النطاق والمخاطر والموارد (13.x)'],
   ['ماذا لو تغيّرت القيادة؟','توسيع الاختبار حول فترة التغيير']]},
]

ar['mcq'] = [
 {'q':'ما نقطة البداية الصحيحة لتقييم مخاطر العملية؟',
  'opts':['قائمة الضوابط الموجودة',
          'أهداف العملية وخطواتها ثم المخاطر التي تهددها',
          'سجل مخاطر المنشأة كما هو',
          'تقارير المدقق الخارجي'],
  'a':1,
  'why':'المخاطر تُشتق من الأهداف والخطوات. البدء من الضوابط ينتج مهمة تفحص ما هو موجود بدل ما هو أهم.'},
 {'q':'أي مما يلي يُعد مخاطرة استمرارية؟',
  'opts':['اعتماد مورد واحد لأهم الخامات',
          'خطأ في احتساب الإهلاك',
          'تأخر مطابقة بنكية شهرًا',
          'زيادة مصاريف السفر'],
  'a':0,
  'why':'الاعتماد على مورد واحد يهدد استمرار التشغيل عند انقطاعه، وهو خطر استمرارية وتركّز.'},
 {'q':'ما أثر الهيكل اللامركزي على تقييم المخاطر؟',
  'opts':['لا أثر',
          'زيادة الحاجة لضوابط مركزية للموافقات والبيانات',
          'إلغاء الحاجة للرقابة',
          'تقليل مخاطر الامتثال'],
  'a':1,
  'why':'اللامركزية توزع القرار، فتزيد مخاطر التفاوت في التطبيق والحاجة إلى ضوابط مركزية للموافقات والبيانات.'},
 {'q':'متى يكون المنهج الرشيق أنسب؟',
  'opts':['عندما يكون النطاق ثابتًا ومحددًا',
          'عندما يكون النطاق متغيرًا وتُطلب سرعة وتسليمات متتابعة',
          'عندما لا يوجد فريق',
          'عندما تكون المخاطر صفرًا'],
  'a':1,
  'why':'المنهج الرشيق يناسب النطاق المتغير والسرعة، عبر دورات قصيرة وتسليمات متتابعة. النطاق الثابت يناسبه المنهج التقليدي.'},
 {'q':'«النظام لا يمنع الاعتماد المزدوج» — ما نوع الفجوة؟',
  'opts':['فجوة كفاءة',
          'فجوة في الضابط الآلي تُسهل التجاوز',
          'فجوة في التدريب',
          'فجوة في السياسة فقط'],
  'a':1,
  'why':'غياب المنع الآلي يعني أن التجاوز ممكن بلا كشف، وهي فجوة تصميم في ضابط وقائي آلي.'},
 {'q':'لماذا يُدمج الجانب التقني في تقييم العملية؟',
  'opts':['لتقليل عدد المهام',
          'لأن الخطر التقني يتحول إلى خطر تشغيلي مباشر على البيانات والمدفوعات والاستمرارية',
          'لأن المعايير تطلب تقريرًا تقنيًا منفصلًا',
          'لأن الإدارة تطلب ذلك'],
  'a':1,
  'why':'الصلاحيات وإدارة التغيير والنسخ الاحتياطي تؤثر مباشرة على صحة البيانات واستمرار العملية، فهي جزء من مخاطر العملية.'},
 {'q':'كيف يُرتب أولوية الاختبار بين مخاطرتين؟',
  'opts':['بسهولة الحصول على البيانات',
          'بالأثر × الاحتمال مقابل الشهية',
          'بطلب الإدارة',
          'بعدد الضوابط الموجودة'],
  'a':1,
  'why':'الأولوية تُبنى على الخطر لا على سهولة التنفيذ ولا على الطلبات، مع مقارنة الشهية لتحديد ما يحتاج إجراءً عاجلًا.'},
 {'q':'مدير عمليات جديد منذ ٦ أسابيع. ما أثر ذلك على التقييم؟',
  'opts':['لا أثر',
          'رفع مخاطر التغيير ويستدعي توسيع الاختبار حول فترة التغيير',
          'تقليل المخاطر لأن القيادة الجديدة أفضل',
          'إلغاء الحاجة لاختبار الضوابط'],
  'a':1,
  'why':'تغيير القيادة يرفع احتمال الأخطاء والتسليم غير الموثق، فيُوسَّع الاختبار حول فترة التغيير ويُفحص تسليم المهام.'},
]

en = {}
en['title'] = 'Assessing the risks of the activity under review'
en['sub'] = ('Part 2 · Section A — building a detailed risk assessment of the process under review, common process '
             'risks, IT, cyber and continuity risks, the effect of structure, culture and change, and choosing the '
             'engagement approach (traditional, agile, integrated, remote) with project management.')

en['tree'] = [
 {'t': 'From enterprise risk to process risk', 'kids': [
   'Tie risks to process objectives',
   'Sources: people, process, systems, third parties',
   'Classify: financial, operational, compliance, technology, reputation',
   'Prioritise by impact and likelihood']},
 {'t': 'Common process risks', 'kids': [
   'Procurement and payments',
   'Inventory and asset management',
   'Supply chain and third parties',
   'Revenue and receivables',
   'Payroll and HR']},
 {'t': 'Technology and continuity risks', 'kids': [
   'Access and permissions',
   'Change management',
   'Cyber security and privacy',
   'Backup and restoration',
   'Business impact analysis']},
 {'t': 'Structure, culture and change', 'kids': [
   'Centralized versus decentralized',
   'Flat versus traditional',
   'In-person versus remote',
   'Changes in people, systems and processes']},
 {'t': 'Engagement approach', 'kids': [
   'Traditional (plan then execute)',
   'Agile (short cycles)',
   'Integrated (with experts and data)',
   'Remote',
   'Project management: scope, time, risk, communication']},
]

en_s1 = [
 {'type':'p','t':'Risk assessment in an engagement is not a copy of the enterprise risk register; it is a detailed reading of this process: where can it fail, what prevents failure, and what tells us it is working today? The difference between a general and a detailed assessment is the difference between “procurement carries risk” and “purchase orders above SAR 50,000 are approved by a single signature in 10% of cases because the system does not enforce the second approval”.'},
 {'type':'p','t':'The right order: start from the process objectives, then the risks that threaten them, then the controls that mitigate them, then the evidence proving they operate. Starting from controls ends in an engagement that examines existing procedures without knowing whether they address the most important risks at all.'},
 {'type':'note','t':'Rule: a detailed assessment produces a prioritised risk list, and for each risk: its source, its effect, the matching control and the evidence to test. A risk with no control and no evidence is the first thing to test.'},
]

en_s2 = [
 {'type':'h','t':'1) Steps of the detailed assessment'},
 {'type':'ol','items':[
   'Understand the process: inputs, steps, outputs, systems, people, third parties.',
   'Define the process objectives and success criteria.',
   'Generate risks for each step (error, delay, override, fraud, outage, data loss).',
   'Assess impact and likelihood and compare with appetite.',
   'Identify existing controls and assess their design.',
   'Decide what needs testing (critical controls) and what analysis will suffice.',
   'Build the work programme from that.']},
 {'type':'h','t':'2) Common process risks and their companions'},
 {'type':'table','title':'Process, key risks, expected control',
  'head':['Process','Risks','Expected control'],
  'rows':[
   ['Procurement and payments','Shell supplier, approval override, inflated prices','Segregation, dual approval, three-way match'],
   ['Inventory','Theft, fictitious write-off, count differences','Surprise periodic counts, receipt separated from recording'],
   ['Supply chain','Single-supplier dependency, interruption','Approved alternates, supplier risk assessment'],
   ['Revenue and receivables','Early revenue, fictitious revenue, bad debts','Revenue-to-cash reconciliation, credit note approval'],
   ['Payroll','Ghost employee, inflated hours','Employee file matching, independent change approval'],
   ['Fixed assets','Non-existent assets, wrong depreciation','Annual count, asset register linked to purchases']]},
 {'type':'p','t':'Note that each row combines three pieces of information: risk, control and evidence needed. That is the shape of the workpaper produced by the assessment, not a bare list of risks.'},
 {'type':'h','t':'3) IT, cyber and continuity risks'},
 {'type':'p','t':'In almost every engagement the technology side is now material: who holds access? How are system changes managed? Is data protected in transit and at rest? Does a backup actually restore? These are not left to a separate technical review; they are integrated into the process assessment because a technology risk becomes an operational risk directly.'},
 {'type':'table','title':'Technical questions the assessment must answer',
  'head':['Area','Question','Evidence required'],
  'rows':[
   ['Access','Who can change supplier master data?','Access report plus change log'],
   ['Change management','Are changes tested before release?','Change tickets and approvals'],
   ['Cyber security','Is there detection and incident response?','Alert logs and response records'],
   ['Privacy','Is personal data identified and protected?','Processing register and policies'],
   ['Backup','Has restoration been tested?','Restoration test report'],
   ['Continuity','Is the business impact analysis current?','BIA and continuity plan']]},
 {'type':'h','t':'4) The effect of structure, culture and change'},
 {'type':'p','t':'Structure changes the distribution of risk: a decentralized organization needs central controls over approvals and data, while a flat organization needs clearer authority because there are fewer intermediate layers. Remote work increases access and supervisory risks and reduces direct observation.'},
 {'type':'p','t':'Culture affects the assessment too: management that reports and fixes errors needs less testing focused on concealment, while management that punishes reporters needs more focus on independent channels. And changes in people, systems or processes during the period raise the likelihood of error and call for wider testing around the change.'},
 {'type':'h','t':'5) Choosing the approach and managing the project'},
 {'type':'table','title':'Approach and when it is chosen',
  'head':['Approach','When used','Effect'],
  'rows':[
   ['Traditional','Fixed scope and known risks','A detailed plan up front'],
   ['Agile','Changing scope and speed required','Short cycles and successive deliverables'],
   ['Integrated','Need for data or technology experts','A mixed team and analytics tools'],
   ['Remote','Multiple sites or travel constraints','Greater reliance on digital evidence']]},
 {'type':'p','t':'Project management is part of planning: clear scope, timeline, responsibilities, management of the engagement’s own risks (late data, unavailable people), and a communication channel with management. An engagement run without a schedule ends in a delay justified afterwards and a report read in a hurry.'},
]

en_s3 = [
 {'type':'p','t':'Questions give a process description and ask for the risks or the action. The order: what is the process objective, what are the steps, where can it fail, what is the control, and is there evidence it works? The incomplete answer is usually the one naming a risk without a control, or a control without evidence.'},
 {'type':'table','title':'A phrase in the description and what it means',
  'head':['Phrase','What it means'],
  'rows':[
   ['“The system does not prevent…”','An automated control gap: override is possible'],
   ['“The same employee approves and pays”','A role conflict'],
   ['“Changes are not tested”','Unmonitored change risk'],
   ['“There is no alternative supplier”','Concentration and continuity risk'],
   ['“The annual count was late”','Inventory accuracy risk'],
   ['“A new department head”','Elevated change risk']]},
]

en_s4 = [
 {'type':'p','t':'A distribution company: procure-to-pay runs across three unintegrated systems, approval above SAR 100,000 sits with the procurement manager alone, no approved alternative exists for the two most important suppliers, the annual count was four months late, and the operations manager started six weeks ago.'},
 {'type':'table','title':'Risk, existing control, gap',
  'head':['Risk','Existing control','Gap'],
  'rows':[
   ['Approval override','Single management approval','No dual approval or clear limits'],
   ['Data error across systems','Manual monthly reconciliation','No integration and no automated match'],
   ['Supply interruption','No approved alternative','No contingency plan'],
   ['Inventory accuracy','Late annual count','A long period with no verification'],
   ['Leadership change','Undocumented handover','No handover review']]},
 {'type':'calc','title':'Prioritising risks by impact and likelihood',
  'lines':[
   ['Approval override: 40% × SAR 2m','800,000'],
   ['Data error: 30% × SAR 1.2m','360,000'],
   ['Supplier interruption: 20% × SAR 3m','600,000'],
   ['Inventory accuracy: 50% × SAR 500k','250,000'],
   ['Leadership change: 35% × SAR 400k','140,000'],
   ['Priority order','Approval override, supplier interruption, data error']]},
 {'type':'p','t':'The plan follows the order: test approval first (all cases above the limit), then assess supplier alternatives, then match data between systems. The count is included as supporting testing rather than a first priority, because its expected effect is lower.'},
 {'type':'note','t':'Note the order rests on a number, not on ease of testing or a management request. That is what separates risk assessment from wish allocation.'},
]

en_s5 = [
 {'type':'ul','items':[
   'A detailed assessment starts from process objectives, not controls.',
   'Each risk has a source, effect, control and evidence.',
   'Common process risks: procurement, inventory, supply, revenue, payroll, assets.',
   'Technology is part of operational risk: access, change, cyber, backup, continuity.',
   'Structure, culture and change alter risk severity.',
   'The approach follows the nature of the engagement.',
   'Project management is part of planning, not a luxury.']},
 {'type':'note','t':'Common mistakes: copying the enterprise risk register; omitting the technology dimension; ordering work by ease of execution; and failing to link leadership or system change to higher risk.'},
]

en_s6 = [
 {'type':'p','t':'A detailed risk assessment turns the risk register into a work plan: prioritised risks, defined controls and required evidence. It covers processes, technology, continuity and the effect of structure, culture and change, then chooses a fitting approach and runs the engagement as a project.'},
 {'type':'ul','items':[
   'Objectives first, then risks, then controls.',
   'Order by impact × likelihood.',
   'Technology is not an appendix.',
   'Change raises risk around its period.',
   'The approach follows the engagement’s nature.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Where does the assessment start?','From the process objectives and steps'],
   ['How are risks ordered?','Impact × likelihood against appetite'],
   ['What is tested first?','The highest risk without an effective control'],
   ['What if systems are not integrated?','Data risk: reconciliation and integration'],
   ['How is the approach chosen?','By scope, risk and resources'],
   ['What if leadership changed?','Widen testing around the change period']]},
]

en['mcq'] = [
 {'q':'What is the correct starting point for a process risk assessment?',
  'opts':['The list of existing controls',
          'The process objectives and steps, then the risks that threaten them',
          'The enterprise risk register as it stands',
          'The external auditor’s reports'],
  'a':1,
  'why':'Risks are derived from objectives and steps. Starting from controls produces an engagement that examines what exists rather than what matters most.'},
 {'q':'Which is a continuity risk?',
  'opts':['Relying on a single supplier for key materials',
          'An error in depreciation',
          'A bank reconciliation one month late',
          'Higher travel expenses'],
  'a':0,
  'why':'Single-supplier dependency threatens continued operations if supply stops, making it a concentration and continuity risk.'},
 {'q':'What is the effect of a decentralized structure on the risk assessment?',
  'opts':['No effect',
          'Greater need for central controls over approvals and data',
          'The need for control disappears',
          'Lower compliance risk'],
  'a':1,
  'why':'Decentralization spreads decision-making, increasing inconsistent application and the need for central approval and data controls.'},
 {'q':'When is an agile approach most suitable?',
  'opts':['When scope is fixed and known',
          'When scope is changing and speed with successive deliverables is required',
          'When there is no team',
          'When risks are zero'],
  'a':1,
  'why':'Agile fits changing scope and speed through short cycles and successive deliverables. Fixed scope suits the traditional approach.'},
 {'q':'“The system does not enforce dual approval” — what kind of gap is this?',
  'opts':['An efficiency gap',
          'An automated control design gap that makes override easy',
          'A training gap',
          'A policy-only gap'],
  'a':1,
  'why':'Without automated enforcement, override is possible without detection, which is a preventive automated control design gap.'},
 {'q':'Why is the technology dimension integrated into the process assessment?',
  'opts':['To reduce the number of engagements',
          'Because technology risk becomes a direct operational risk to data, payments and continuity',
          'Because the Standards require a separate technical report',
          'Because management asks for it'],
  'a':1,
  'why':'Access, change management and backups directly affect data integrity and continuity, so they are part of process risk.'},
 {'q':'How is testing priority set between two risks?',
  'opts':['By ease of obtaining data',
          'By impact × likelihood against appetite',
          'By management request',
          'By the number of existing controls'],
  'a':1,
  'why':'Priority rests on risk, not on convenience or requests, with appetite used to identify what needs immediate action.'},
 {'q':'A new operations manager started six weeks ago. What is the effect on the assessment?',
  'opts':['No effect',
          'Higher change risk, requiring wider testing around the change period',
          'Lower risk because new leadership is better',
          'No need to test controls'],
  'a':1,
  'why':'Leadership change raises the likelihood of error and undocumented handover, so testing is widened around that period and handover is examined.'},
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

d = {'slug':'c2-02','crumb_ar':'الجزء الثاني · القسم أ · الموضوع ٢','crumb_en':'Part 2 · Section A · Topic 2',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-02.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
