# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مثلث الغش وأنماطه ومؤشرات الخطر'
ar['sub'] = ('الجزء الأول · القسم د (مخاطر الغش) — مفاهيم مخاطر الغش، مثلث الغش وعناصره الثلاثة، '
             'أنماط الغش الشائعة في اختلاس الأصول والفساد والغش في القوائم المالية، '
             'ومؤشرات الخطر على مستوى المنشأة ومستوى العملية.')

ar['tree'] = [
 {'t': 'مفاهيم الغش', 'kids': [
   'فعل متعمد لتحقيق منفعة بوسائل خادعة',
   'مخاطر الغش جزء من مخاطر المنشأة',
   'ليس خطأً غير مقصود ولا مخالفة سياسة بسيطة']},
 {'t': 'مثلث الغش', 'kids': [
   'الحافز أو الضغط',
   'الفرصة',
   'التبرير',
   'إضافات: القدرة (المعرفة والمنصب)']},
 {'t': 'أنماط الغش', 'kids': [
   'اختلاس الأصول: سحب نقدي، فواتير وهمية، رواتب وهمية، مصاريف',
   'الفساد: رشوة، عمولات سرية، تضارب مصالح',
   'الغش في القوائم: إيراد وهمي، إخفاء التزامات، إفصاح مضلل']},
 {'t': 'مؤشرات الخطر — مستوى المنشأة', 'kids': [
   'ثقافة متساهلة ونبرة قيادة ضعيفة',
   'ضغط أداء غير واقعي',
   'دوران مرتفع في المالية والمشتريات',
   'معاملات مع أطراف ذات علاقة بلا إفصاح']},
 {'t': 'مؤشرات الخطر — مستوى العملية', 'kids': [
   'شخص واحد يتحكم بالدورة كاملة',
   'تسويات متكررة وتجاوزات صلاحيات',
   'مستندات ناقصة أو معدّلة',
   'أنماط دفع غير معتادة']},
 {'t': 'دور المراجع الداخلي', 'kids': [
   'تقييم مخاطر الغش أثناء التخطيط',
   'تصميم إجراءات تكشف الغش',
   'الإبلاغ عن المؤشرات لا التحقيق بدل الإدارة',
   'التنسيق مع التحقيقات السابقة']},
]

s1 = [
 {'type':'p','t':'الغش فعل متعمد: شخص يستخدم الخداع للحصول على منفعة. ليس خطأً محاسبيًا، ولا مخالفة إجراء بسيطة، ولا سوء تقدير. هذا التعمد هو ما يجعل مخاطر الغش مختلفة: لا تُكتشف بالفحص العادي للأرقام، بل بفهم الدافع والفرصة والسلوك.'},
 {'type':'p','t':'مثلث الغش يفسّر لماذا يحدث: ضغط (دين، هدف أداء، نمط حياة)، وفرصة (ضعف رقابة أو تجاوز صلاحيات)، وتبرير («الشركة مدينة لي»، «الجميع يفعلها»). الفرصة هي الجزء الذي تستطيع المنشأة التحكم فيه، لذلك يركز المراجع على الضوابط التي تقللها.'},
 {'type':'note','t':'قاعدة: المراجع الداخلي لا يبحث عن الغش في كل معاملة، بل يقيّم مخاطره ويصمم إجراءات تزيد احتمال كشفه، ويبلّغ عن المؤشرات للمستوى المخوّل.'},
]

s2 = [
 {'type':'h','t':'١) مثلث الغش وعناصره'},
 {'type':'table','title':'العنصر، معناه، ومثال عملي',
  'head':['العنصر','المعنى','مثال'],
  'rows':[
   ['الحافز/الضغط','سبب شخصي أو مؤسسي يدفع للغش','موظف عليه ديون، أو هدف بيع غير واقعي'],
   ['الفرصة','ضعف يسمح بالفعل والتمويه','صلاحية صرف كاملة بيد شخص واحد'],
   ['التبرير','منطق داخلي يجعل الفعل مقبولًا','«سأردها لاحقًا»، «الشركة لا تلاحظ»'],
   ['القدرة','معرفة تقنية ومنصب يسمح بالتنفيذ','محاسب يعرف نقاط ضعف المطابقة']]},
 {'type':'h','t':'٢) أنماط الغش الشائعة'},
 {'type':'table','title':'النمط، أمثلة، ومؤشراته',
  'head':['النمط','أمثلة','مؤشرات'],
  'rows':[
   ['اختلاس نقدي','سحب من الصندوق، تلاعب بالودائع','فروق نقدية متكررة، تأخير الإيداع'],
   ['فواتير وهمية','مورد صوري، فواتير مكررة','مورد جديد بلا سجل، عناوين متطابقة'],
   ['رواتب وهمية','موظف غير موجود، ساعات مضاعفة','موظف بلا ملف، حسابات بنكية مكررة'],
   ['مصاريف','مطالبات شخصية، إيصالات معدلة','مطالبات متكررة بحدود دنيا'],
   ['مخزون','سرقة، شطب وهمي','فروق جرد متكررة في أصناف معينة'],
   ['فساد','رشوة، عمولات سرية','مورد يفوز دائمًا، أسعار أعلى من السوق'],
   ['غش القوائم','إيراد مبكر، إخفاء التزام','نمو إيراد بلا تدفق نقدي مقابل']]},
 {'type':'h','t':'٣) مؤشرات الخطر'},
 {'type':'ul','items':[
   'مستوى المنشأة: ثقافة متساهلة، ضغط أداء غير واقعي، تعامل استثنائي مع أشخاص، معاملات مع أطراف ذات علاقة بلا إفصاح، دوران مرتفع في المالية والمشتريات.',
   'مستوى العملية: شخص واحد يتحكم بالدورة كاملة، تجاوزات صلاحيات، تسويات متكررة، مستندات ناقصة أو معدلة، أنماط دفع غير معتادة، أرقام هواتف أو حسابات مكررة.',
   'مستوى الأفراد: نمط حياة يفوق الدخل، رفض الإجازات، إصرار على الاحتفاظ بمهام معينة، توتر عند طلب مستندات.']},
 {'type':'p','t':'مؤشر الخطر إشارة لا إدانة. مجموعه المترابط هو ما يستحق التحقيق، لا مؤشر منفرد. المراجع الذي يعتبر كل مؤشر غشًا يستهلك موارده ويظلم الناس؛ والذي يتجاهلها يترك الباب مفتوحًا.'},
]

s3 = [
 {'type':'p','t':'في أسئلة الغش، يُعطى سيناريو والمطلوب تصنيفه: أي نوع من الغش؟ وما مؤشر الخطر؟ وما الإجراء الأول؟ الإجراء الأول عادةً هو جمع دليل إضافي وتوثيق، لا مواجهة الشخص ولا إبلاغ الجهات الخارجية.'},
 {'type':'table','title':'المؤشر والإجراء المناسب',
  'head':['المؤشر','الإجراء المناسب'],
  'rows':[
   ['مورد يفوز بكل المنافسات بأسعار أعلى','تحليل مقارنة أسعار وعقود، وفحص علاقات الموردين'],
   ['موظف يرفض الإجازة ويصر على مهامه','مراجعة دورة العملية كاملة والتحقق من المستندات الأصلية'],
   ['فروق جرد متكررة في صنف واحد','تحليل حركة الصنف ومقارنة استلامه بصرفه'],
   ['مورد جديد بعنوان يطابق عنوان موظف','التحقق من سجل الموردين وبياناته البنكية'],
   ['تسويات متكررة قبل إغلاق الشهر','فحص قيود التسوية ومصدرها والموافقات']]},
 {'type':'p','t':'الإبلاغ: المراجع يبلّغ عن المؤشرات للمدير التنفيذي للمراجعة، الذي يقرر مع الإدارة القانونية والمجلس ما إذا كانت المسألة تحقيقًا. المراجع لا يتحول إلى محقق تلقائيًا، لكنه يوثّق ما وجد ويحفظ الدليل.'},
]

s4 = [
 {'type':'p','t':'شركة توزيع: مدير المشتريات لديه صلاحية إنشاء مورد وإصدار أمر شراء واعتماده حتى ٢٠٠ ألف ريال. تحليل بيانات السنة أظهر أن ٦ موردين جدد حصلوا على ٤٨٪ من إجمالي المشتريات، وأن أحد الموردين يشترك في رقم هاتف مع موظف في المشتريات، وأن متوسط أسعار الموردين الجدد أعلى ١١٪ من الموردين القدامى.'},
 {'type':'table','title':'المؤشر والتحليل',
  'head':['المؤشر','ما يعنيه','الإجراء'],
  'rows':[
   ['صلاحية كاملة بيد شخص واحد','فرصة واضحة (فصل مهام مفقود)','فحص دورة كاملة من الإنشاء للدفع'],
   ['٦ موردين جدد بـ٤٨٪ من المشتريات','تركيز غير طبيعي','تحليل ملكية الموردين وعلاقاتهم'],
   ['رقم هاتف مشترك مع موظف','مؤشر تضارب مصالح','التحقق من المستندات الأصلية والتحويلات البنكية'],
   ['أسعار أعلى ١١٪','أثر مالي محتمل','مقارنة بعروض سوقية لخمس سلع']]},
 {'type':'calc','title':'تقدير التعرض المالي',
  'lines':[
   ['إجمالي المشتريات','٢٤٬٠٠٠٬٠٠٠ ريال'],
   ['مشتريات الموردين الجدد (٤٨٪)','١١٬٥٢٠٬٠٠٠ ريال'],
   ['فرق السعر ١١٪','١٬٢٦٧٬٢٠٠ ريال'],
   ['تقدير متحفظ (٣٠٪ من الفرق لاحتمال مبرر تجاري)','٣٨٠٬١٦٠ ريال'],
   ['تكلفة فحص موسّع (٤٠ ساعة × ٣٤٠)','١٣٬٦٠٠ ريال'],
   ['القرار','الفحص الموسّع مجدٍ بوضوح (٢٨ ضعف التكلفة)']]},
 {'type':'p','t':'التوصية: فصل صلاحيات إنشاء المورد واعتماد أمر الشراء والدفع، إلزام النظام بمطابقة بيانات المورد مع ملف الموظفين، وتقرير استثناءات شهري. هذه الضوابط تغلق الفرصة التي تُبنى عليها الأنماط الثلاثة: مورد صوري، تضارب مصالح، وأسعار مضخمة.'},
 {'type':'note','t':'لاحظ: لم نثبت غشًا. أثبتنا مؤشرات وفرصة وأثرًا ماليًا محتملًا. هذا هو مستوى الاستنتاج الصحيح للمراجع الداخلي في مرحلة الكشف.'},
]

s5 = [
 {'type':'ul','items':[
   'الغش فعل متعمد، لا خطأ ولا مخالفة إجراء.',
   'مثلث الغش: ضغط، فرصة، تبرير؛ وتضيف بعض الأطر القدرة.',
   'أنماط: اختلاس أصول، فساد، غش قوائم مالية.',
   'مؤشرات المنشأة: ثقافة، ضغط، دوران، أطراف ذات علاقة.',
   'مؤشرات العملية: تركيز صلاحيات، تجاوزات، مستندات ناقصة، أنماط دفع.',
   'المؤشر إشارة لا إدانة، ومجموع المؤشرات هو ما يستحق التحقيق.',
   'المراجع يوثّق ويبلّغ، ولا يواجه ولا يحقق بدل الإدارة.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار مؤشر منفرد دليل غش؛ مواجهة المشتبه به مباشرة؛ تجاهل تحليل البيانات لأن العينة لم تكشف شيئًا؛ والخلط بين مسؤولية المراجع ومسؤولية التحقيق.'},
]

s6 = [
 {'type':'p','t':'مخاطر الغش تُفهم بمثلث الغش، وتُصنَّف إلى اختلاس وفساد وغش قوائم، وتُكتشف بمؤشرات على مستوى المنشأة والعملية والفرد. المراجع الداخلي يقيّم المخاطر ويصمم إجراءات ويبلّغ عن المؤشرات بدليل موثق.'},
 {'type':'ul','items':[
   'الفرصة هي العنصر القابل للتحكم بالضوابط.',
   'الأنماط الثلاثة الرئيسية تُحفظ بأمثلتها.',
   'تحليل البيانات أداة كشف قوية في الغش.',
   'المؤشر يحتاج سياقًا ومجموعة.',
   'الإبلاغ والتوثيق قبل أي مواجهة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما أركان مثلث الغش؟','ضغط، فرصة، تبرير (+ القدرة)'],
   ['أي الأنماط أخطر ماليًا؟','غش القوائم المالية عمومًا، وأكثرها شيوعًا اختلاس الأصول'],
   ['كيف تُقيَّم مؤشرات الخطر؟','بالتحليل المترابط لا بالمؤشر المنفرد'],
   ['ما الإجراء الأول عند وجود مؤشر؟','توثيق وجمع دليل إضافي ثم إبلاغ المدير التنفيذي للمراجعة'],
   ['هل يحقق المراجع بنفسه؟','لا؛ يبلّغ ويساند، والتحقيق قرار إداري/قانوني']]},
]

ar['mcq'] = [
 {'q':'ما العنصر الذي تستطيع المنشأة التحكم فيه مباشرة من عناصر مثلث الغش؟',
  'opts':['الحافز أو الضغط','الفرصة','التبرير','نمط الحياة الشخصي'],
  'a':1,
  'why':'الفرصة تُقلَّل بالضوابط وفصل المهام والرقابة الكاشفة. الضغط والتبرير شخصيان، ويصعب على المنشأة التحكم فيهما مباشرة.'},
 {'q':'موظف لديه صلاحية إنشاء مورد وإصدار أمر شراء واعتماده. أي عنصر من مثلث الغش يعززه هذا الوضع؟',
  'opts':['التبرير','الفرصة','الحافز','القدرة فقط'],
  'a':1,
  'why':'تركيز الصلاحيات يخلق الفرصة للفعل والتمويه. القدرة عنصر مكمل، لكن جوهر المشكلة هنا هو الفرصة الناتجة عن غياب فصل المهام.'},
 {'q':'أي مما يلي يُعد مؤشر خطر على مستوى المنشأة؟',
  'opts':['فاتورة بلا أمر شراء',
          'ثقافة متساهلة وضغط أداء غير واقعي',
          'مورد جديد في السجل',
          'تأخر مطابقة بنكية شهر واحد'],
  'a':1,
  'why':'الثقافة وضغط الأداء مؤشرات على مستوى المنشأة. الفاتورة بلا أمر شراء ومورد جديد مؤشرات عملية تحتاج سياقًا.'},
 {'q':'أي نمط غش يظهر عادة في إخفاء التزامات أو الاعتراف بإيراد قبل استحقاقه؟',
  'opts':['اختلاس الأصول','الفساد','الغش في القوائم المالية','سرقة المخزون'],
  'a':2,
  'why':'الغش في القوائم المالية يحوّل الأرقام المعلنة: إيراد مبكر، إخفاء التزام، تقييم مبالغ فيه. الاختلاس والفساد يخصان الأصول والمعاملات.'},
 {'q':'ما الإجراء الأول عند اكتشاف مؤشر قوي لتضارب مصالح مورد مع موظف؟',
  'opts':['مواجهة الموظف مباشرة',
          'توثيق المؤشر وجمع دليل إضافي ثم إبلاغ المدير التنفيذي للمراجعة',
          'إبلاغ الجهة التنظيمية فورًا',
          'إغلاق الملف حتى تتضح الأمور'],
  'a':1,
  'why':'التوثيق والدليل الإضافي ثم الإبلاغ الداخلي هو المسار المهني. المواجهة قد تتيح إتلاف الدليل، والإبلاغ الخارجي قرار أعلى من مستوى المراجع.'},
 {'q':'موردون جدد يستحوذون على ٤٨٪ من المشتريات وأسعارهم أعلى ١١٪. ما التفسير الأنسب؟',
  'opts':['دليل قاطع على غش',
          'مؤشرات تستدعي فحصًا موسّعًا وتحليل علاقات وبيانات',
          'أمر طبيعي في كل الشركات',
          'خطأ في تحليل البيانات'],
  'a':1,
  'why':'هذه مؤشرات لا إثبات. تستدعي فحصًا موسّعًا للملكية والعلاقات والمستندات والتحويلات، مع تقدير التعرض المالي.'},
 {'q':'أي ضابط يقلل فرصة الفواتير الوهمية أكثر من غيره؟',
  'opts':['تدريب الموظفين على الأخلاق',
          'فصل صلاحيات إنشاء المورد والاعتماد والدفع مع مطابقة بيانات الموردين بالموظفين',
          'زيادة عدد الموظفين في المشتريات',
          'مراجعة التقارير الشهرية'],
  'a':1,
  'why':'الفصل والمطابقة يغلقان الفرصة تقنيًا. التدريب مفيد لكنه لا يمنع الفعل، وزيادة العدد بلا فصل صلاحيات لا تحل المشكلة.'},
 {'q':'ما دور المراجع الداخلي في التحقيق في الغش؟',
  'opts':['يتولى التحقيق بدلًا عن الإدارة',
          'يبلّغ عن المؤشرات ويساند التحقيق ضمن حدود دوره ويحفظ الدليل',
          'يقرر العقوبات',
          'يوقف الموظف عن العمل'],
  'a':1,
  'why':'التحقيق قرار إداري/قانوني بمستوى أعلى. المراجع يوثّق ويبلّغ ويساند، ولا يقرر العقوبات ولا يوقف الموظفين.'},
]

en = {}
en['title'] = 'The fraud triangle, fraud schemes and red flags'
en['sub'] = ('Part 1 · Section D (Fraud Risks) — concepts of fraud risk, the three elements of the fraud triangle, '
             'common schemes in asset misappropriation, corruption and financial statement fraud, and red flags at '
             'entity and process level.')

en['tree'] = [
 {'t': 'Fraud concepts', 'kids': [
   'A deliberate act to obtain benefit by deception',
   'Fraud risk is part of enterprise risk',
   'Not an unintentional error or a minor policy breach']},
 {'t': 'The fraud triangle', 'kids': [
   'Incentive or pressure',
   'Opportunity',
   'Rationalization',
   'Extension: capability']},
 {'t': 'Fraud schemes', 'kids': [
   'Asset misappropriation: cash, false invoices, ghost payroll, expenses',
   'Corruption: bribery, kickbacks, conflicts of interest',
   'Financial statement fraud: fictitious revenue, concealed liabilities']},
 {'t': 'Entity-level red flags', 'kids': [
   'Tolerant culture and weak tone at the top',
   'Unrealistic performance pressure',
   'High turnover in finance and procurement',
   'Undisclosed related-party dealings']},
 {'t': 'Process-level red flags', 'kids': [
   'One person controls the whole cycle',
   'Frequent adjustments and override of limits',
   'Missing or altered documents',
   'Unusual payment patterns']},
 {'t': 'The auditor’s role', 'kids': [
   'Assess fraud risk in planning',
   'Design procedures that can detect fraud',
   'Report indicators, do not investigate in management’s place',
   'Coordinate with prior investigations']},
]

en_s1 = [
 {'type':'p','t':'Fraud is deliberate: someone uses deception to obtain a benefit. It is not an accounting error, a minor procedural breach or a poor estimate. That deliberateness is what makes fraud risk different: it is not found by ordinary testing of the numbers but by understanding motive, opportunity and behaviour.'},
 {'type':'p','t':'The fraud triangle explains why it happens: pressure (debt, a target, a lifestyle), opportunity (weak control or overridden limits) and rationalization (“the company owes me”, “everyone does it”). Opportunity is the part the organization can control, which is why the auditor focuses on the controls that reduce it.'},
 {'type':'note','t':'Rule: internal audit does not hunt for fraud in every transaction; it assesses the risk, designs procedures that increase the chance of detection, and reports indicators to the authorized level.'},
]

en_s2 = [
 {'type':'h','t':'1) The fraud triangle and its elements'},
 {'type':'table','title':'Element, meaning and a practical example',
  'head':['Element','Meaning','Example'],
  'rows':[
   ['Incentive / pressure','A personal or organizational reason to commit fraud','An employee with debts, or an unrealistic sales target'],
   ['Opportunity','A weakness that allows the act and its concealment','Full payment authority in one person’s hands'],
   ['Rationalization','An internal logic that makes the act acceptable','“I will pay it back”, “the company will not notice”'],
   ['Capability','Technical knowledge and position to execute','An accountant who knows the reconciliation weaknesses']]},
 {'type':'h','t':'2) Common fraud schemes'},
 {'type':'table','title':'Scheme, examples and indicators',
  'head':['Scheme','Examples','Indicators'],
  'rows':[
   ['Cash misappropriation','Till withdrawals, deposit manipulation','Repeat cash differences, delayed deposits'],
   ['False invoicing','A shell supplier, duplicate invoices','New supplier with no history, matching addresses'],
   ['Ghost payroll','A non-existent employee, inflated hours','Employee with no file, duplicate bank accounts'],
   ['Expense fraud','Personal claims, altered receipts','Repeated claims just below the limit'],
   ['Inventory','Theft, fictitious write-offs','Repeat count differences in specific items'],
   ['Corruption','Bribery, kickbacks','One supplier always wins, prices above market'],
   ['Financial statement fraud','Early revenue, concealed liabilities','Revenue growth with no matching cash flow']]},
 {'type':'h','t':'3) Red flags'},
 {'type':'ul','items':[
   'Entity level: a tolerant culture, unrealistic performance pressure, exceptional treatment of individuals, undisclosed related-party dealings, high turnover in finance and procurement.',
   'Process level: one person controls the whole cycle, overridden limits, frequent adjustments, missing or altered documents, unusual payment patterns, duplicated phone numbers or bank accounts.',
   'Individual level: a lifestyle beyond income, refusal to take leave, insistence on keeping certain tasks, tension when documents are requested.']},
 {'type':'p','t':'A red flag is a signal, not a conviction. It is the cluster that deserves investigation, not a single indicator. An auditor who treats every flag as fraud wastes resources and harms people; one who ignores them leaves the door open.'},
]

en_s3 = [
 {'type':'p','t':'Fraud questions give a scenario and ask for classification: which scheme, which red flag, and what is the first action? The first action is usually to gather further evidence and document, not to confront the person or notify external authorities.'},
 {'type':'table','title':'Indicator and appropriate action',
  'head':['Indicator','Appropriate action'],
  'rows':[
   ['A supplier wins every tender at higher prices','Price and contract comparison, and examination of supplier relationships'],
   ['An employee refuses leave and insists on keeping tasks','Review the whole process and verify original documents'],
   ['Repeat inventory differences in one item','Analyse the item’s movement and compare receipts with issues'],
   ['A new supplier shares an employee’s address','Verify the supplier register and bank details'],
   ['Frequent adjustments before month-end','Examine the adjustment entries, their source and approvals']]},
 {'type':'p','t':'Reporting: the auditor reports indicators to the CAE, who decides with legal and the board whether the matter becomes an investigation. The auditor does not automatically become an investigator, but documents findings and preserves evidence.'},
]

en_s4 = [
 {'type':'p','t':'A distribution company: the procurement manager can create a supplier, raise a purchase order and approve it up to SAR 200,000. Analysis of the year’s data showed six new suppliers took 48% of total purchases, one supplier shares a phone number with a procurement employee, and the new suppliers’ average prices are 11% above existing suppliers.'},
 {'type':'table','title':'Indicator and analysis',
  'head':['Indicator','What it suggests','Action'],
  'rows':[
   ['Full authority in one person','A clear opportunity (segregation missing)','Test a full cycle from creation to payment'],
   ['Six new suppliers at 48% of purchases','Unusual concentration','Analyse supplier ownership and relationships'],
   ['A shared phone number with an employee','A conflict-of-interest indicator','Verify original documents and bank transfers'],
   ['Prices 11% higher','A possible financial effect','Compare with market quotes for five items']]},
 {'type':'calc','title':'Estimating the financial exposure',
  'lines':[
   ['Total purchases','SAR 24,000,000'],
   ['Purchases from new suppliers (48%)','SAR 11,520,000'],
   ['Price difference 11%','SAR 1,267,200'],
   ['Conservative estimate (30% of the difference for legitimate reasons)','SAR 380,160'],
   ['Cost of extended testing (40 hours × SAR 340)','SAR 13,600'],
   ['Decision','Extended testing is clearly justified (28 times the cost)']]},
 {'type':'p','t':'Recommendation: separate the authority to create a supplier, approve a purchase order and pay; make the system match supplier data against the employee file; and issue a monthly exception report. These controls close the opportunity behind all three schemes: a shell supplier, a conflict of interest, and inflated prices.'},
 {'type':'note','t':'Notice: no fraud was proven. Indicators, an opportunity and a possible financial effect were established. That is the right level of conclusion for internal audit at the detection stage.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Fraud is deliberate, not an error or a procedural breach.',
   'The triangle: pressure, opportunity, rationalization; some frameworks add capability.',
   'Schemes: asset misappropriation, corruption, financial statement fraud.',
   'Entity red flags: culture, pressure, turnover, related parties.',
   'Process red flags: concentrated authority, overrides, missing documents, payment patterns.',
   'A flag is a signal, not a conviction; the cluster matters.',
   'The auditor documents and reports, and does not confront or investigate in management’s place.']},
 {'type':'note','t':'Common mistakes: treating a single indicator as proof; confronting a suspect directly; ignoring data analytics because the sample showed nothing; and confusing the auditor’s role with the investigator’s.'},
]

en_s6 = [
 {'type':'p','t':'Fraud risk is understood through the triangle, classified into misappropriation, corruption and financial statement fraud, and detected through entity-, process- and individual-level red flags. Internal audit assesses the risk, designs procedures and reports indicators with documented evidence.'},
 {'type':'ul','items':[
   'Opportunity is the element controls can change.',
   'The three main scheme families are memorised with examples.',
   'Data analytics is a powerful detection tool.',
   'A flag needs context and company.',
   'Document and report before any confrontation.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What are the triangle’s elements?','Pressure, opportunity, rationalization (+ capability)'],
   ['Which scheme is usually the most costly?','Financial statement fraud; the most common is asset misappropriation'],
   ['How are red flags assessed?','In clusters, not individually'],
   ['What is the first action on a strong indicator?','Document, gather further evidence, report to the CAE'],
   ['Does the auditor investigate personally?','No; it reports and supports, and investigation is a management or legal decision']]},
]

en['mcq'] = [
 {'q':'Which element of the fraud triangle can the organization directly control?',
  'opts':['Incentive or pressure','Opportunity','Rationalization','Personal lifestyle'],
  'a':1,
  'why':'Opportunity is reduced through controls, segregation of duties and detective oversight. Pressure and rationalization are personal and harder for the organization to control directly.'},
 {'q':'An employee can create a supplier, raise a purchase order and approve it. Which triangle element does this strengthen?',
  'opts':['Rationalization','Opportunity','Incentive','Capability only'],
  'a':1,
  'why':'Concentrated authority creates the opportunity to act and conceal. Capability is a supporting element, but the core problem here is the opportunity created by missing segregation.'},
 {'q':'Which is an entity-level red flag?',
  'opts':['An invoice without a purchase order',
          'A tolerant culture and unrealistic performance pressure',
          'A new supplier in the register',
          'A bank reconciliation one month late'],
  'a':1,
  'why':'Culture and performance pressure are entity-level indicators. The others are process indicators that need context.'},
 {'q':'Which scheme involves concealing liabilities or recognising revenue early?',
  'opts':['Asset misappropriation','Corruption','Financial statement fraud','Inventory theft'],
  'a':2,
  'why':'Financial statement fraud manipulates reported figures: early revenue, concealed liabilities, overstated valuations. Misappropriation and corruption concern assets and transactions.'},
 {'q':'What is the first action when a strong conflict-of-interest indicator links a supplier to an employee?',
  'opts':['Confront the employee directly',
          'Document the indicator, gather further evidence and report to the CAE',
          'Notify the regulator immediately',
          'Close the file until things become clearer'],
  'a':1,
  'why':'Documentation and further evidence followed by internal reporting is the professional route. Confrontation may allow evidence to be destroyed, and external reporting is a decision above the auditor’s level.'},
 {'q':'New suppliers take 48% of purchases with prices 11% higher. What is the best interpretation?',
  'opts':['Conclusive proof of fraud',
          'Indicators requiring extended testing, relationship analysis and data review',
          'A normal pattern in every company',
          'A data analysis error'],
  'a':1,
  'why':'These are indicators, not proof. They justify extended testing of ownership, relationships, documents and transfers, together with a financial exposure estimate.'},
 {'q':'Which control most reduces the chance of false invoicing?',
  'opts':['Ethics training for staff',
          'Segregating supplier creation, approval and payment, and matching supplier data to employee records',
          'Adding more procurement staff',
          'Reviewing monthly reports'],
  'a':1,
  'why':'Segregation and matching close the opportunity technically. Training helps but does not prevent the act, and adding staff without segregation does not fix the structure.'},
 {'q':'What is internal audit’s role in a fraud investigation?',
  'opts':['Conduct the investigation instead of management',
          'Report indicators, support the investigation within its role and preserve evidence',
          'Decide disciplinary penalties',
          'Suspend the employee from work'],
  'a':1,
  'why':'Investigation is a management and legal decision at a higher level. The auditor documents, reports and supports, and does not decide penalties or suspensions.'},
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

d = {'slug':'c1-09','crumb_ar':'الجزء الأول · القسم د · الموضوع ٩','crumb_en':'Part 1 · Section D · Topic 9',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-09.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
