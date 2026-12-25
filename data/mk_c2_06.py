# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'المراجعة التحليلية والنتائج والسبب الجذري'
ar['sub'] = ('الجزء الثاني · القسم ب — أساليب المراجعة التحليلية (النسب والانحرافات والاتجاهات والمعلومات غير المالية '
             'والمقارنات المرجعية)، مقارنة الوضع القائم بمعيار التقييم، عناصر النتيجة، تحليل السبب الجذري، '
             'وتقييم أهمية النتيجة (المعايير 14.2 و14.3).')

ar['tree'] = [
 {'t': 'المراجعة التحليلية', 'kids': [
   'النسب المالية والتشغيلية',
   'تحليل الانحرافات',
   'الاتجاهات الزمنية',
   'المعلومات غير المالية',
   'المقارنات المرجعية']},
 {'t': 'من الفرق إلى النتيجة', 'kids': [
   'الوضع القائم (Condition)',
   'المعيار (Criteria)',
   'الفرق = نتيجة محتملة',
   'السبب (Cause)',
   'الأثر (Effect)']},
 {'t': 'السبب الجذري', 'kids': [
   'لماذا؟ خمس مرات',
   'مخطط السبب والأثر (عظمة السمكة)',
   'أسباب: أفراد، عملية، نظام، سياسة، تدريب',
   'تجنب معالجة الأعراض']},
 {'t': 'أهمية النتيجة', 'kids': [
   'الأثر المالي',
   'الأثر على الأهداف والمخاطر',
   'التكرار والانتشار',
   'الحساسية والسمعة والامتثال']},
]

s1 = [
 {'type':'p','t':'المراجعة التحليلية تجيب على سؤال: هل هذا الرقم معقول بالنسبة لبقية الأرقام وللماضي وللمتوقع؟ حين تخرج نسبة أو انحراف عن النمط، فهذه إشارة تحتاج تفسيرًا — قد يكون التفسير مشروعًا (موسم، تغيّر سعر، توسع) وقد يكون نتيجة (تجاوز، خطأ، غش).'},
 {'type':'p','t':'النتيجة ليست «شيئًا لاحظته»، بل فجوة بين وضع قائم ومعيار. «اعتماد أمر الشراء يتم بتوقيع واحد» ليست نتيجة بعد؛ النتيجة أن: الوضع القائم = ١٠٪ من الأوامر بتوقيع واحد، والمعيار = اعتماد مزدوج فوق ٥٠ ألفًا، والأثر = تعرض لصرف غير مخوّل، والسبب = النظام لا يفرض الاعتماد الثاني.'},
 {'type':'note','t':'قاعدة: كل نتيجة تحتاج خمسة عناصر — معيار، وضع قائم، سبب، أثر، وتوصية. النتيجة التي تفتقد السبب تعالج عرضًا، والتي تفتقد الأثر لا تُقنع أحدًا بأولويتها.'},
]

s2 = [
 {'type':'h','t':'١) أساليب المراجعة التحليلية'},
 {'type':'table','title':'الأسلوب، ما يكشفه، ومثاله',
  'head':['الأسلوب','ما يكشفه','مثال'],
  'rows':[
   ['النسب','علاقات غير منطقية','هامش الربح يتراجع مع ثبات الأسعار'],
   ['الانحرافات','فروق عن الموازنة أو الفترة السابقة','مصروف الصيانة أعلى ٤٠٪'],
   ['الاتجاهات','تغيّر مع مرور الوقت','تزايد أعمار المدينين ٣ أرباع متتالية'],
   ['غير مالية','تعارض بين مؤشرات التشغيل والمال','عدد الشحنات ثابت والإيراد زاد ٣٠٪'],
   ['المقارنات المرجعية','فرق عن السوق أو الفروع','تكلفة المتر في فرع أعلى ٢٥٪']]},
 {'type':'p','t':'قوة التحليل في المقارنة: رقم وحده لا يقول شيئًا، لكن مقارنته بالموازنة أو بالفترة السابقة أو بفرع مشابه أو بمتوسط السوق تعطيه معنى. لذلك يبدأ المراجع التحليل بتحديد «بماذا أقارن؟» قبل «ماذا أقول؟».'},
 {'type':'h','t':'٢) من الفرق إلى النتيجة'},
 {'type':'p','t':'عندما يظهر فرق، تُسأل ثلاثة أسئلة: هل الفرق حقيقي أم نتيجة خطأ في البيانات؟ ما تفسيره المشروع المحتمل؟ وهل يخالف معيارًا؟ لا تتحول الفروق إلى نتائج إلا إذا خالفت معيارًا محددًا، وإلا بقيت ملاحظة تحليلية.'},
 {'type':'table','title':'عناصر النتيجة الخمسة',
  'head':['العنصر','السؤال','مثال'],
  'rows':[
   ['المعيار','ما المطلوب؟','اعتماد مزدوج فوق ٥٠ ألفًا (سياسة)'],
   ['الوضع القائم','ما الذي يحدث فعلًا؟','٤ من ٤٠ أمرًا بتوقيع واحد'],
   ['السبب','لماذا يحدث؟','النظام لا يفرض الاعتماد الثاني'],
   ['الأثر','ماذا يترتب عليه؟','تعرض لصرف ٧٢٠ ألفًا بلا اعتماد'],
   ['التوصية','ماذا نفعل؟','منع آلي + تقرير استثناءات شهري']]},
 {'type':'h','t':'٣) تحليل السبب الجذري'},
 {'type':'p','t':'السبب الجذري ليس أول تفسير يخطر ببالك. «الموظف أهمل» ليس سببًا جذريًا بل عرض. الأسباب الجذرية عادةً في: تصميم العملية، صلاحيات النظام، غياب تدريب، سياسة غير واضحة، أو ضغط أداء. أداة بسيطة: اسأل «لماذا؟» خمس مرات، أو استخدم مخطط السبب والأثر (أفراد، عملية، نظام، سياسة، بيئة).'},
 {'type':'p','t':'مثال: تجاوز الاعتماد ← لماذا؟ لأن النظام يسمح ← لماذا؟ لأن قاعدة الاعتماد المزدوج لم تُفعّل في إعدادات النظام ← لماذا؟ لأن التغيير نُفذ دون اختبار ضوابط ← لماذا؟ لأن إدارة التغيير لا تتضمن مراجعة رقابية. السبب الجذري هنا في إدارة التغيير، لا في الموظف.'},
 {'type':'h','t':'٤) تقييم أهمية النتيجة'},
 {'type':'ul','items':[
   'الأثر المالي المباشر وغير المباشر.',
   'الأثر على تحقيق الأهداف والمخاطر الاستراتيجية.',
   'التكرار والانتشار: حالة واحدة أم نمط عام؟',
   'الحساسية: هل تمس امتثالًا أو سمعة أو سلامة؟',
   'قابلية التصحيح: هل يمكن معالجتها بسرعة؟']},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُعطى جدول أرقام ويُطلب استنتاج أو تحديد نتيجة. الترتيب: احسب النسبة أو الانحراف، قارنه بمرجع، ابحث عن تفسير مشروع، ثم اسأل: هل هناك معيار مخالف؟ وإذا كان، ما السبب الجذري وما الأثر؟'},
 {'type':'table','title':'الإشارة والقراءة الأولى',
  'head':['الإشارة','القراءة'],
  'rows':[
   ['إيراد يرتفع والنقد ثابت','جودة إيراد: بيع على الحساب أو إيراد مبكر'],
   ['تكلفة المتر أعلى في فرع','كفاءة تشغيل أو أسعار شراء أو تسعير تحويل'],
   ['مصروف صيانة يقفز','تأجيل سابق أو عطل كبير أو بند غير عادي'],
   ['مخزون يزيد أسرع من المبيعات','بطء حركة أو شطب غير مسجل'],
   ['مصروف سفر عند حد السياسة','نمط تجنب الاعتماد']]},
]

s4 = [
 {'type':'p','t':'شركة خدمات: إيراد الربع الثالث ٤٨ مليونًا مقابل موازنة ٤٢ مليونًا (+١٤٪)، والنقد من العملاء ٣١ مليونًا فقط، والذمم المدينة زادت من ١٢ إلى ٢٦ مليونًا، ومصروف الصيانة ٣٫٢ مليون مقابل ٢٫١ مليون في الربع السابق.'},
 {'type':'table','title':'التحليل والقراءة',
  'head':['البند','الحساب','القراءة'],
  'rows':[
   ['نمو الإيراد','+١٤٪ عن الموازنة','إيجابي لكن يحتاج تفسيرًا'],
   ['التحصيل النقدي','٣١ ÷ ٤٨ = ٦٥٪','تحصيل ضعيف مقابل ٨٥٪ المعتاد'],
   ['نمو الذمم','+١١٦٪','إشارة على جودة إيراد أو تحصيل'],
   ['أعمار الذمم','٤٠٪ فوق ٩٠ يومًا','خطر خسائر ائتمانية'],
   ['الصيانة','+٥٢٪','تفسير: عطل كبير أو بند مرحّل']]},
 {'type':'calc','title':'الأثر المالي التقديري',
  'lines':[
   ['الذمم المدينة الحالية','٢٦٬٠٠٠٬٠٠٠'],
   ['الذمم لو تحققت نسبة التحصيل المعتادة','١٩٬٥٠٠٬٠٠٠'],
   ['الفارق','٦٬٥٠٠٬٠٠٠'],
   ['نسبة الذمم فوق ٩٠ يومًا','٤٠٪ = ١٠٬٤٠٠٬٠٠٠'],
   ['خسارة ائتمانية متوقعة (١٠٪ من المتأخر)','١٬٠٤٠٬٠٠٠'],
   ['القرار','نتيجة عالية: فحص سياسة الاعتراف بالإيراد والتحصيل']]},
 {'type':'note','t':'لم نستنتج غشًا. أثبتنا فجوة بين الأداء الحالي والمتوقع، وحددنا أثرًا محتملًا، وحددنا ما يجب فحصه. هذا هو المستوى الصحيح للاستنتاج التحليلي.'},
]

s5 = [
 {'type':'ul','items':[
   'التحليل يقارن رقمًا بمرجع ليعطيه معنى.',
   'الأساليب: نسب، انحرافات، اتجاهات، غير مالية، مقارنات مرجعية.',
   'النتيجة = معيار + وضع قائم + سبب + أثر + توصية.',
   'السبب الجذري في التصميم أو السياسة أو النظام، لا في «إهمال الموظف».',
   'أهمية النتيجة تُقاس بالأثر والتكرار والحساسية.',
   'الفرق بلا معيار يبقى ملاحظة لا نتيجة.']},
 {'type':'note','t':'أخطاء شائعة: الاكتفاء بالفرق بلا تفسير؛ قبول أول تفسير كسبب جذري؛ نتيجة بلا أثر مالي أو مخاطري؛ وتوصية تعالج العرض لا السبب.'},
]

s6 = [
 {'type':'p','t':'المراجعة التحليلية تكشف الأرقام الخارجة عن النمط، والنتيجة تُبنى بمقارنة الوضع القائم بمعيار، ثم سبب جذري وأثر وتوصية. وأهمية النتيجة تحدد أولويتها في التقرير والمتابعة.'},
 {'type':'ul','items':[
   'لا رقم بلا مرجع للمقارنة.',
   'النتيجة تحتاج خمسة عناصر.',
   'السبب الجذري يُسأل عنه خمس مرات.',
   'الأثر يحوّل الملاحظة إلى قرار.',
   'التوصية تعالج السبب لا العرض.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُقرأ نسبة؟','بمقارنتها بموازنة أو فترة أو فرع أو سوق'],
   ['متى يصبح الفرق نتيجة؟','عندما يخالف معيارًا محددًا'],
   ['كيف يُحدد السبب الجذري؟','بأسئلة متتابعة أو مخطط سبب وأثر'],
   ['كيف تُقاس الأهمية؟','أثر مالي ومخاطري وتكرار وحساسية'],
   ['ما شكل التوصية؟','إصلاح تصميم يعالج السبب']]},
]

ar['mcq'] = [
 {'q':'ما الذي يحوّل فرقًا تحليليًا إلى نتيجة؟',
  'opts':['حجم الفرق',
          'مخالفته لمعيار تقييم محدد',
          'رأي الإدارة',
          'تكرار الفرق فقط'],
  'a':1,
  'why':'الفرق يصبح نتيجة عندما يخالف معيارًا. بلا معيار يبقى ملاحظة تحليلية تحتاج تفسيرًا.'},
 {'q':'أي مما يلي يمثل السبب الجذري لتجاوز الاعتماد؟',
  'opts':['إهمال الموظف',
          'عدم تفعيل قاعدة الاعتماد المزدوج في النظام مع غياب مراجعة رقابية لتغييرات الإعدادات',
          'زيادة حجم المشتريات',
          'نقص عدد الموظفين'],
  'a':1,
  'why':'السبب الجذري في تصميم النظام وإدارة التغيير. الإهمال عرض يحتاج تفسيرًا أعمق، والحجم والنقص ظروف لا أسباب مباشرة.'},
 {'q':'إيراد يرتفع ١٤٪ والتحصيل النقدي ٦٥٪ بدل ٨٥٪. ما القراءة الأنسب؟',
  'opts':['أداء ممتاز',
          'إشارة على جودة إيراد أو مشكلة تحصيل تحتاج فحصًا',
          'خطأ في البيانات حتمًا',
          'أمر طبيعي في كل الشركات'],
  'a':1,
  'why':'فجوة التحصيل مع نمو الإيراد مؤشر على جودة الإيراد أو التحصيل، وتستدعي فحص سياسة الاعتراف والأعمار.'},
 {'q':'ما عناصر النتيجة الخمسة؟',
  'opts':['المعيار، الوضع، السبب، الأثر، التوصية',
          'الرقم، التاريخ، الاسم، القسم، المرفق',
          'الملاحظة، الرأي، الحكم، العقوبة، المتابعة',
          'المخاطرة، الضابط، الاختبار، العينة، النتيجة'],
  'a':0,
  'why':'النتيجة المهنية تتكون من معيار ووضع قائم وسبب وأثر وتوصية، وهذا ما يجعلها قابلة للتصرف والمساءلة.'},
 {'q':'متى تكون المقارنة المرجعية مفيدة؟',
  'opts':['عندما تُقارن منشأة مشابهة في الحجم والنشاط',
          'عندما تُقارن أي منشأة بأي منشأة',
          'عندما تُقارن بأرقام غير موثقة',
          'عندما تُستخدم بدلًا من المعيار'],
  'a':0,
  'why':'المقارنة المرجعية تعطي معنى عندما تكون الجهة قابلة للمقارنة في الحجم والنشاط والظروف، وإلا كانت مضللة.'},
 {'q':'نتيجة بلا أثر محدد. ما مشكلتها؟',
  'opts':['لا مشكلة',
          'لا تُظهر لماذا يجب التصرف ولا أولوية المعالجة',
          'تطيل التقرير فقط',
          'تخالف المعايير لأنها ناقصة العناصر'],
  'a':1,
  'why':'الأثر يحوّل الملاحظة إلى قرار. بدونه لا يعرف القارئ لماذا يخصص موارد للإصلاح.'},
 {'q':'ماذا تعني «المعلومات غير المالية» في المراجعة التحليلية؟',
  'opts':['أرقام غير مدققة',
          'مؤشرات تشغيلية كعدد الشحنات وساعات العمل ومعدلات الإنتاج',
          'بيانات خارجية',
          'تقديرات الإدارة'],
  'a':1,
  'why':'المعلومات غير المالية مؤشرات تشغيلية تربط بالمالية لكشف التعارض، مثل ثبات الشحنات مع زيادة الإيراد.'},
 {'q':'ما التوصية المناسبة لنتيجة سببها الجذري إعدادات نظام؟',
  'opts':['توعية الموظفين',
          'تفعيل القاعدة في النظام وإضافة مراجعة دورية لتغييرات الإعدادات',
          'زيادة عدد الموظفين',
          'تأجيل المعالجة للسنة القادمة'],
  'a':1,
  'why':'التوصية تعالج السبب: تفعيل القاعدة وضابط فوقها يراقب التغييرات. التوعية لا تغيّر الإعداد.'},
]

en = {}
en['title'] = 'Analytical review, findings and root cause'
en['sub'] = ('Part 2 · Section B — analytical techniques (ratios, variances, trends, non-financial information and '
             'benchmarking), comparing the condition with the criteria, the elements of a finding, root cause analysis '
             'and assessing significance (Standards 14.2 and 14.3).')

en['tree'] = [
 {'t': 'Analytical review', 'kids': [
   'Financial and operational ratios',
   'Variance analysis',
   'Trends over time',
   'Non-financial information',
   'Benchmarking']},
 {'t': 'From difference to finding', 'kids': [
   'Condition',
   'Criteria',
   'The difference becomes a potential finding',
   'Cause',
   'Effect']},
 {'t': 'Root cause', 'kids': [
   'Ask why five times',
   'Cause and effect (fishbone)',
   'People, process, system, policy, training',
   'Avoid treating symptoms']},
 {'t': 'Significance', 'kids': [
   'Financial effect',
   'Effect on objectives and risk',
   'Frequency and spread',
   'Sensitivity, reputation and compliance']},
]

en_s1 = [
 {'type':'p','t':'Analytical review answers one question: is this number plausible against the other numbers, against history and against expectation? When a ratio or variance leaves the pattern, it is a signal that needs explanation: the explanation may be legitimate (season, price change, expansion) or it may be a finding (override, error, fraud).'},
 {'type':'p','t':'A finding is not “something I noticed” but a gap between a condition and criteria. “Purchase orders are approved by one signature” is not yet a finding; the finding is: condition = 10% of orders with a single signature, criteria = dual approval above SAR 50,000, effect = exposure to unauthorised spending, cause = the system does not enforce the second approval.'},
 {'type':'note','t':'Rule: every finding has five elements — criteria, condition, cause, effect and recommendation. A finding without a cause treats a symptom, and one without an effect convinces nobody of its priority.'},
]

en_s2 = [
 {'type':'h','t':'1) Analytical techniques'},
 {'type':'table','title':'Technique, what it reveals, example',
  'head':['Technique','What it reveals','Example'],
  'rows':[
   ['Ratios','Implausible relationships','Margin falls while prices are stable'],
   ['Variances','Differences from budget or prior period','Maintenance expense 40% higher'],
   ['Trends','Change over time','Receivables ageing rising three quarters running'],
   ['Non-financial','Conflict between operational and financial measures','Shipments flat while revenue rises 30%'],
   ['Benchmarking','Difference from market or other branches','Cost per metre 25% higher in one branch']]},
 {'type':'p','t':'The power of analysis is comparison: a number alone says nothing, but comparing it with budget, prior period, a similar branch or the market gives it meaning. That is why the auditor decides “compared with what?” before “what does it say?”.'},
 {'type':'h','t':'2) From difference to finding'},
 {'type':'p','t':'When a difference appears, three questions follow: is it real or a data error? what legitimate explanation might exist? and does it breach a criterion? Differences become findings only when they breach a defined criterion; otherwise they stay analytical observations.'},
 {'type':'table','title':'The five elements of a finding',
  'head':['Element','Question','Example'],
  'rows':[
   ['Criteria','What is required?','Dual approval above SAR 50,000 (policy)'],
   ['Condition','What actually happens?','4 of 40 orders with one signature'],
   ['Cause','Why does it happen?','The system does not enforce the second approval'],
   ['Effect','What follows?','Exposure of SAR 720,000 spent without approval'],
   ['Recommendation','What should be done?','Automated block plus a monthly exception report']]},
 {'type':'h','t':'3) Root cause analysis'},
 {'type':'p','t':'The root cause is not the first explanation that comes to mind. “The employee was careless” is a symptom, not a cause. Root causes usually sit in process design, system permissions, missing training, unclear policy or performance pressure. A simple tool: ask “why?” five times, or use a cause-and-effect (fishbone) chart across people, process, system, policy and environment.'},
 {'type':'p','t':'Example: approval override → why? the system allows it → why? the dual approval rule was not enabled in configuration → why? the change was implemented without control testing → why? change management does not include a control review. The root cause is in change management, not the employee.'},
 {'type':'h','t':'4) Assessing significance'},
 {'type':'ul','items':[
   'Direct and indirect financial effect.',
   'Effect on achieving objectives and strategic risk.',
   'Frequency and spread: one case or a pattern?',
   'Sensitivity: does it touch compliance, reputation or safety?',
   'Correctability: can it be fixed quickly?']},
]

en_s3 = [
 {'type':'p','t':'Questions give a table of numbers and ask for a conclusion or a finding. The order: compute the ratio or variance, compare it with a reference, look for a legitimate explanation, then ask whether a criterion is breached; if so, what is the root cause and the effect?'},
 {'type':'table','title':'Signal and first reading',
  'head':['Signal','Reading'],
  'rows':[
   ['Revenue rising with flat cash','Revenue quality: credit sales or early recognition'],
   ['Higher cost per metre in a branch','Operating efficiency, purchase prices or transfer pricing'],
   ['Maintenance expense jumps','Prior deferral, a major breakdown or an unusual item'],
   ['Inventory growing faster than sales','Slow movement or unrecorded write-off'],
   ['Travel expense sitting at the policy limit','A pattern of avoiding approval']]},
]

en_s4 = [
 {'type':'p','t':'A services company: Q3 revenue SAR 48 million against a budget of 42 million (+14%), cash collected from customers only SAR 31 million, receivables rose from 12 to 26 million, and maintenance expense was SAR 3.2 million against 2.1 million the prior quarter.'},
 {'type':'table','title':'Analysis and reading',
  'head':['Item','Calculation','Reading'],
  'rows':[
   ['Revenue growth','+14% over budget','Positive but needs explanation'],
   ['Cash collection','31 ÷ 48 = 65%','Weak against a usual 85%'],
   ['Receivables growth','+116%','A signal on revenue quality or collection'],
   ['Ageing','40% over 90 days','Credit loss risk'],
   ['Maintenance','+52%','Explanation: a major breakdown or a deferred item']]},
 {'type':'calc','title':'Estimated financial effect',
  'lines':[
   ['Current receivables','SAR 26,000,000'],
   ['Receivables at the usual collection rate','SAR 19,500,000'],
   ['Difference','SAR 6,500,000'],
   ['Receivables over 90 days','40% = SAR 10,400,000'],
   ['Expected credit loss (10% of overdue)','SAR 1,040,000'],
   ['Decision','A high finding: examine revenue recognition policy and collection']]},
 {'type':'note','t':'No fraud was concluded. A gap between actual and expected performance was established, its likely effect quantified, and what must be examined identified. That is the right level for an analytical conclusion.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Analysis compares a number with a reference to give it meaning.',
   'Techniques: ratios, variances, trends, non-financial, benchmarking.',
   'A finding = criteria + condition + cause + effect + recommendation.',
   'Root causes sit in design, policy or systems, not in “employee carelessness”.',
   'Significance is measured by effect, frequency and sensitivity.',
   'A difference without a criterion remains an observation.']},
 {'type':'note','t':'Common mistakes: stopping at the difference without explanation; accepting the first explanation as root cause; a finding with no financial or risk effect; and a recommendation that treats the symptom.'},
]

en_s6 = [
 {'type':'p','t':'Analytical review exposes numbers outside the pattern, and a finding is built by comparing the condition with criteria, then cause, effect and recommendation. Significance sets its priority in the report and in follow-up.'},
 {'type':'ul','items':[
   'No number without a comparison reference.',
   'A finding needs five elements.',
   'Ask why five times for the root cause.',
   'The effect turns an observation into a decision.',
   'The recommendation treats the cause, not the symptom.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is a ratio read?','Against budget, prior period, a peer branch or the market'],
   ['When does a difference become a finding?','When it breaches a defined criterion'],
   ['How is the root cause found?','Through successive whys or a cause-and-effect chart'],
   ['How is significance measured?','Financial and risk effect, frequency, sensitivity'],
   ['What shape should the recommendation take?','A design fix that addresses the cause']]},
]

en['mcq'] = [
 {'q':'What turns an analytical difference into a finding?',
  'opts':['The size of the difference',
          'A breach of a defined evaluation criterion',
          'Management’s opinion',
          'Repetition alone'],
  'a':1,
  'why':'A difference becomes a finding when it breaches a criterion. Without criteria it remains an analytical observation needing explanation.'},
 {'q':'Which is the root cause of an approval override?',
  'opts':['Employee carelessness',
          'The dual approval rule was not enabled, with no control review over configuration changes',
          'Higher procurement volume',
          'Staff shortages'],
  'a':1,
  'why':'The root cause is in system design and change management. Carelessness is a symptom, and volume or staffing are circumstances rather than direct causes.'},
 {'q':'Revenue rises 14% while cash collection is 65% instead of 85%. What is the best reading?',
  'opts':['Excellent performance',
          'A signal on revenue quality or collection requiring examination',
          'Certainly a data error',
          'Normal in every company'],
  'a':1,
  'why':'A collection gap alongside revenue growth indicates revenue quality or collection issues and calls for examining recognition policy and ageing.'},
 {'q':'What are the five elements of a finding?',
  'opts':['Criteria, condition, cause, effect, recommendation',
          'Number, date, name, department, attachment',
          'Observation, opinion, judgement, penalty, follow-up',
          'Risk, control, test, sample, result'],
  'a':0,
  'why':'A professional finding comprises criteria, condition, cause, effect and recommendation, which makes it actionable and accountable.'},
 {'q':'When is benchmarking useful?',
  'opts':['When comparing a similar organization in size and activity',
          'When comparing any organization with any other',
          'When comparing with undocumented figures',
          'When used instead of criteria'],
  'a':0,
  'why':'Benchmarking gives meaning when the comparator is similar in size, activity and circumstances; otherwise it misleads.'},
 {'q':'A finding without a stated effect. What is the problem?',
  'opts':['None',
          'It does not show why action is needed or how to prioritise it',
          'It only makes the report longer',
          'It breaches the Standards for being incomplete'],
  'a':1,
  'why':'The effect turns an observation into a decision. Without it the reader cannot see why resources should go to remediation.'},
 {'q':'What does “non-financial information” mean in analytical review?',
  'opts':['Unaudited figures',
          'Operational indicators such as shipments, hours worked and production rates',
          'External data',
          'Management estimates'],
  'a':1,
  'why':'Non-financial information is operational indicators linked to financial data to expose contradictions, such as flat shipments with rising revenue.'},
 {'q':'What recommendation fits a finding whose root cause is system configuration?',
  'opts':['Staff awareness',
          'Enable the rule in the system and add periodic review of configuration changes',
          'Add more staff',
          'Defer remediation to next year'],
  'a':1,
  'why':'The recommendation addresses the cause: enable the rule and add a control above it that monitors changes. Awareness does not change configuration.'},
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

d = {'slug':'c2-06','crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٦','crumb_en':'Part 2 · Section B · Topic 6',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-06.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
