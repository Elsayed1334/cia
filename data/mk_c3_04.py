# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الخطة القائمة على المخاطر وتوزيع الموارد'
ar['sub'] = ('الجزء الثالث · القسم ب — كيف تُبنى الخطة السنوية من سجل المخاطر وكون المراجعة، وكيف تُرتَّب '
             'الأولويات بمعايير موزونة، وكيف تُطابق الخطة بالساعات المتاحة، ومتى تُحدَّث الخطة ولمن تُعتمد '
             '(المعايير 9.1 و9.4 و9.5).')

ar['tree'] = [
 {'t': 'المدخلات', 'kids': [
   'سجل المخاطر واستراتيجية المنشأة',
   'نتائج المهام السابقة والتوصيات المفتوحة',
   'المخاطر الناشئة والتغيرات',
   'خريطة التأكيد وتغطية الآخرين']},
 {'t': 'الترتيب', 'kids': [
   'كون المراجعة وقابلية التدقيق',
   'الاحتمال والأثر والسرعة',
   'نضج الرقابة وشهية المخاطر',
   'معايير موزونة ونتيجة رقمية']},
 {'t': 'المطابقة', 'kids': [
   'ساعات الخطة مقابل القدرة',
   'احتياطي للمهام غير المخططة',
   'توزيع على مدار السنة',
   'خيارات عند العجز']},
 {'t': 'الحياة', 'kids': [
   'اعتماد المجلس',
   'تحديث دوري ربع سنوي',
   'تعديل موثق عند التغير',
   'إبلاغ المخاطر غير المغطاة']},
]

s1 = [
 {'type':'p','t':'الخطة القائمة على المخاطر ليست قائمة طلبات الإدارة، وليست توزيعًا متساويًا على الإدارات. هي ترتيب أولويات محدود الموارد: كون المراجعة كلها تُقيَّم، ثم يُختار ما يُنفَّذ فعلًا بما يتسع له الوقت، ويُبلَّغ المجلس بما لم يُغطَّ ولماذا.'},
 {'type':'p','t':'الخطة تُبنى في اتجاهين: من المخاطر إلى المهام (أعلى المخاطر تُراجَع أولًا)، ومن الموارد إلى الواقع (كم مهمة تحتمل الساعات المتاحة). والخطة التي تتجاهل الساعات تُنتج تأخيرًا في كل مهمة، وهي أسوأ من خطة أصغر صادقة.'},
 {'type':'note','t':'قاعدة: الخطة تُعتمد من المجلس، وتُبنى على تقييم مخاطر موثق، وتُحدَّث عند تغيّر المخاطر، وتُقاس بنسبة تغطية المخاطر العالية لا بعدد المهام.'},
]

s2 = [
 {'type':'h','t':'١) مدخلات الخطة'},
 {'type':'table','title':'ما يُغذّي الخطة',
  'head':['المدخل','ما يُستخرج منه'],
  'rows':[
   ['سجل مخاطر المنشأة','المخاطر الأعلى وشهية المخاطر'],
   ['استراتيجية المنشأة','التغيرات والتوسعات والضغوط المستقبلية'],
   ['نتائج المهام السابقة','مناطق الضعف المتكررة والتوصيات المفتوحة'],
   ['خريطة التأكيد','ما يغطيه الآخرون وما لا يغطيه أحد'],
   ['مقابلات أصحاب المصلحة','مخاطر لا تظهر في السجل'],
   ['المخاطر الناشئة','تقنية، تنظيمية، سوق، استدامة']]},
 {'type':'h','t':'٢) كون المراجعة والترتيب'},
 {'type':'p','t':'كون المراجعة هو قائمة الوحدات القابلة للتدقيق: عمليات، نظم، فروع، مشاريع، عقود. ولكل وحدة يُقدَّر: الاحتمال، والأثر المالي والتشغيلي والسمعي، وسرعة التطور، ونضج الرقابة، ووجود تغيير جوهري، والتعقيد، والتعرض للغش أو المخالفة.'},
 {'type':'table','title':'نموذج ترتيب موزون (مثال)',
  'head':['المعيار','الوزن'],
  'rows':[
   ['الأثر المالي والتشغيلي','٣٠٪'],
   ['الاحتمال','٢٠٪'],
   ['نضج الرقابة (ضعف = درجة أعلى)','٢٠٪'],
   ['التغير والتعقيد','١٥٪'],
   ['الامتثال والتعرض للغش','١٠٪'],
   ['توقعات أصحاب المصلحة','٥٪']]},
 {'type':'p','t':'الدرجة الموزونة تحوّل الحكم إلى ترتيب قابل للمناقشة. لكن الوزن نفسه حكم مهني يُعتمد، ويُوثّق، ويُراجع سنويًا. والنموذج لا يُلغي الحكم: خطر بدرجة متوسطة لكنه جديد تمامًا قد يستحق مهمة استكشافية.'},
 {'type':'h','t':'٣) من الترتيب إلى الخطة'},
 {'type':'p','t':'بعد الترتيب تُقدَّر الساعات لكل مهمة، ثم تُجمع وتُقارن بالساعات المتاحة. الفرق يُعالج بأحد أربعة خيارات: تقليص عدد المهام، تقصير نطاق بعضها، الاستعانة بمشاركة خارجية، أو طلب موارد من المجلس. وتُوزّع المهام على أرباع السنة بما يوازن الحمل ويلائم مواسم العمل.'},
 {'type':'table','title':'بنية الخطة النموذجية',
  'head':['البند','الحساب'],
  'rows':[
   ['مهام مخططة','٧٠–٧٥٪ من الساعات المتاحة'],
   ['مهام غير مخططة وطلبات','١٠–١٥٪'],
   ['متابعة التوصيات','٥٪'],
   ['إدارة وتدريب','١٠–١٥٪'],
   ['احتياطي','٣–٥٪ داخل المهام المخططة']]},
 {'type':'h','t':'٤) حياة الخطة'},
 {'type':'ul','items':[
   'تُعتمد من المجلس قبل بدء السنة.',
   'تُحدَّث دوريًا (ربع سنوي) بمخاطر جديدة أو تغيّر أولويات.',
   'كل تعديل جوهري يُوثَّق ويُبلَّغ للمجلس.',
   'المخاطر العالية غير المغطاة تُذكر صريحًا مع سبب عدم التغطية.',
   'التنسيق مع الآخرين يمنع ازدواج التغطية ويوسّعها بلا ساعات إضافية.']},
]

s3 = [
 {'type':'p','t':'الأسئلة هنا حسابية أو حوكمية: تُعطى مخاطر وساعات وقدرة، ويُطلب الاختيار أو التعديل. الترتيب: أعلى المخاطر أولًا، ثم مطابقة الساعات، ثم ما تبقّى يُبلَّغ لا يُهمَل.'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['الإدارة تطلب إضافة مهمة منخفضة المخاطر','تُدرج فقط إذا لم تُزاحم خطرًا أعلى، وباعتماد المجلس'],
   ['خطر جديد عالي في منتصف السنة','تعديل الخطة وتأجيل مهمة أقل خطرًا وتوثيق التعديل'],
   ['ساعات الخطة تتجاوز القدرة','تقليص أو مشاركة خارجية أو طلب موارد، مع إبلاغ المجلس'],
   ['المراجع الخارجي يغطي عملية بالكامل','مراجعة الاعتماد عليها وتقليل الساعات مع الحفاظ على التأكيد'],
   ['طلب مالك عملية تأجيل مهمة عالية المخاطر','رفض التأجيل أو إبلاغ المجلس بسبب التأجيل'],
   ['مخاطر عالية بلا تغطية','تُذكر في الخطة مع خطة معالجة أو قبول مخاطر موثق']]},
 {'type':'p','t':'في أسئلة «من يعتمد الخطة؟» الجواب المجلس. وفي «ما أول مدخل للخطة؟» الجواب تقييم المخاطر، لا طلبات الإدارة. وفي «كيف تُقاس جودة الخطة؟» بنسبة تغطية المخاطر العالية والالتزام بالساعات.'},
]

s4 = [
 {'type':'p','t':'كون المراجعة فيه ٢٤ عملية. الترتيب أنتج ٣ عمليات عالية المخاطر (٣٢٠ ساعة لكل منها)، و٨ متوسطة (١٦٠ ساعة)، والباقي منخفض. الساعات المتاحة للتنفيذ ١٬٨٤٨ ساعة، ويجب ترك احتياطي ٥٪ للمهام الطارئة.'},
 {'type':'calc','title':'مطابقة الخطة بالقدرة',
  'lines':[
   ['الساعات المتاحة للتنفيذ','١٬٨٤٨'],
   ['احتياطي للمهام غير المخططة (٥٪)','٩٢ ساعة'],
   ['المتاح للمهام المخططة','١٬٧٥٦ ساعة'],
   ['٣ عمليات عالية المخاطر × ٣٢٠','٩٦٠ ساعة'],
   ['المتبقي بعد العالية','٧٩٦ ساعة'],
   ['عدد العمليات المتوسطة الممكنة (٧٩٦ ÷ ١٦٠)','٤ عمليات (٦٤٠ ساعة)'],
   ['المتبقي','١٥٦ ساعة'],
   ['تغطية المخاطر العالية','١٠٠٪'],
   ['تغطية المتوسطة','٤ من ٨ = ٥٠٪'],
   ['القرار','تنفيذ العالية والأربع المتوسطة، وإبلاغ المجلس بأن ٤ عمليات متوسطة غير مغطاة مع بديل: مشاركة خارجية بـ١٥٦ ساعة']]},
 {'type':'note','t':'لاحظ أن الاحتياطي يؤخذ قبل التوزيع لا بعده. الخطة التي تستهلك كل الساعات لا تترك مجالًا لطلب طارئ من المجلس، فتُنفَّذ الطلبات على حساب المهام المخططة بلا قرار.'},
]

s5 = [
 {'type':'ul','items':[
   'الخطة قائمة على المخاطر لا على الطلبات.',
   'كون المراجعة يُقيَّم بمعايير موزونة موثقة.',
   'الاحتياطي يُخصم قبل التوزيع.',
   'الخطة تُطابق بالساعات المتاحة لا بالساعات النظرية.',
   'تُعتمد من المجلس وتُحدَّث ربع سنويًا.',
   'المخاطر العالية غير المغطاة تُبلَّغ صريحًا.',
   'التنسيق مع الآخرين يقلل الازدواج.',
   'كل تعديل جوهري يُوثَّق.']},
 {'type':'note','t':'أخطاء شائعة: بناء الخطة على طلبات الإدارة؛ تجاهل المخاطر الناشئة؛ تجاوز القدرة؛ عدم ذكر غير المغطى؛ وتعديل الخطة شفهيًا بلا اعتماد.'},
]

s6 = [
 {'type':'p','t':'الخطة القائمة على المخاطر تربط كون المراجعة بالمخاطر والقدرة: تُرتَّب الوحدات بمعايير موزونة، تُقدَّر الساعات، تُخصم الاحتياطيات، ثم تُطابق بالساعات المتاحة وتُعتمد من المجلس. وما لا يُغطى يُقال صريحًا، والخطة تُحدَّث عند تغيّر المخاطر لا في نهاية السنة.'},
 {'type':'ul','items':[
   'المخاطر توجه الاختيار.',
   'المعايير تُوثَّق لتصبح قابلة للمناقشة.',
   'القدرة تحدّد الحجم.',
   'غير المغطى يُعلن.',
   'الخطة وثيقة حية لا جدولًا جامدًا.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما أول مدخل للخطة؟','تقييم مخاطر مبني على سجل المخاطر واستراتيجية المنشأة'],
   ['كيف تُرتَّب الوحدات؟','بدرجة موزونة موثقة قابلة للمناقشة'],
   ['كيف يُحسب الاحتياطي؟','نسبة من الساعات المتاحة تُخصم قبل التوزيع'],
   ['متى تُعدّل الخطة؟','عند خطر جديد أو تغيّر أولوية، باعتماد المجلس'],
   ['ما الذي يُبلَّغ عن غير المغطى؟','المخاطر العالية غير المغطاة وسببها والبديل'],
   ['كيف يُستفاد من عمل الآخرين؟','بتقييم إمكانية الاعتماد لتقليل الازدواج لا لإلغاء التأكيد']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['المتاح للمهام المخططة','الساعات المتاحة − الاحتياطي − المتابعة − الإدارة'],
   ['الدرجة الموزونة','مجموع (درجة المعيار × وزنه)'],
   ['نسبة تغطية المخاطر العالية','المخاطر العالية المغطاة ÷ إجمالي العالية'],
   ['عدد المهام الممكنة','الساعات المتاحة للمهام ÷ متوسط ساعات المهمة']]},
]

en = {}
en['title'] = 'The risk-based audit plan and resourcing'
en['sub'] = ('Part 3 · Section B — how the annual plan is built from the risk register and the audit universe, '
             'how priorities are ranked with weighted criteria, how the plan is matched to available hours, '
             'and when it is refreshed and who approves it (Standards 9.1, 9.4 and 9.5).')

en['tree'] = [
 {'t': 'Inputs', 'kids': [
   'The risk register and organizational strategy',
   'Prior engagement results and open actions',
   'Emerging risks and changes',
   'The assurance map and others’ coverage']},
 {'t': 'Ranking', 'kids': [
   'The audit universe and audibility',
   'Likelihood, impact and velocity',
   'Control maturity and risk appetite',
   'Weighted criteria and a numeric score']},
 {'t': 'Matching', 'kids': [
   'Plan hours against capacity',
   'A contingency for unplanned work',
   'Spread across the year',
   'Options when hours are short']},
 {'t': 'Lifecycle', 'kids': [
   'Board approval',
   'Quarterly refresh',
   'Documented changes',
   'Reporting uncovered risk']},
]

en_s1 = [
 {'type':'p','t':'A risk-based plan is not a list of management requests, and not an equal share per department. It is a prioritized allocation of limited resources: the whole audit universe is assessed, then only what the available hours can carry is selected, and the board is told what is not covered and why.'},
 {'type':'p','t':'The plan is built in two directions: from risk to engagements (the highest risks are audited first) and from resources to reality (how many engagements the available hours can carry). A plan that ignores hours produces lateness on every engagement, which is worse than a smaller, honest plan.'},
 {'type':'note','t':'Rule: the plan is board-approved, built on a documented risk assessment, refreshed when risks change, and measured by high-risk coverage rather than by the number of engagements.'},
]

en_s2 = [
 {'type':'h','t':'1) Plan inputs'},
 {'type':'table','title':'What feeds the plan',
  'head':['Input','What is drawn from it'],
  'rows':[
   ['The organizational risk register','The highest risks and risk appetite'],
   ['Organizational strategy','Changes, expansions and future pressure'],
   ['Prior engagement results','Recurring weaknesses and open actions'],
   ['The assurance map','What others cover and what nobody covers'],
   ['Stakeholder interviews','Risks that are not on the register'],
   ['Emerging risks','Technology, regulatory, market, sustainability']]},
 {'type':'h','t':'2) The audit universe and ranking'},
 {'type':'p','t':'The audit universe is the list of auditable units: processes, systems, branches, projects, contracts. Each unit is assessed for likelihood, financial, operational and reputational impact, velocity of change, control maturity, significant change, complexity, and exposure to fraud or non-compliance.'},
 {'type':'table','title':'A weighted ranking model (example)',
  'head':['Criterion','Weight'],
  'rows':[
   ['Financial and operational impact','30%'],
   ['Likelihood','20%'],
   ['Control maturity (weaker scores higher)','20%'],
   ['Change and complexity','15%'],
   ['Compliance and fraud exposure','10%'],
   ['Stakeholder expectations','5%']]},
 {'type':'p','t':'The weighted score turns judgment into a ranking that can be discussed. The weights themselves are professional judgment: approved, documented and reviewed annually. The model does not remove judgment: a medium-scoring but entirely new risk may justify an exploratory engagement.'},
 {'type':'h','t':'3) From ranking to plan'},
 {'type':'p','t':'After ranking, hours are estimated per engagement, summed and compared with available hours. The difference is handled in one of four ways: fewer engagements, narrower scope on some, co-sourcing, or a resource request to the board. Engagements are spread across quarters to balance load and respect business seasons.'},
 {'type':'table','title':'A typical plan structure',
  'head':['Line','Calculation'],
  'rows':[
   ['Planned engagements','70–75% of available hours'],
   ['Unplanned work and requests','10–15%'],
   ['Follow-up on actions','5%'],
   ['Management and training','10–15%'],
   ['Contingency','3–5% inside planned engagements']]},
 {'type':'h','t':'4) The plan’s lifecycle'},
 {'type':'ul','items':[
   'Approved by the board before the year starts.',
   'Refreshed periodically, usually quarterly, for new risks or shifting priorities.',
   'Every material change is documented and reported to the board.',
   'High risks not covered are stated explicitly with the reason.',
   'Coordination with others prevents duplicated coverage and widens it without extra hours.']},
]

en_s3 = [
 {'type':'p','t':'Questions here are quantitative or governance-based: risks, hours and capacity are given and a selection or adjustment is required. The order: highest risks first, then match the hours, then report what remains rather than dropping it silently.'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['Management requests a low-risk engagement','Include only if it does not displace a higher risk, with board approval'],
   ['A new high risk appears mid-year','Amend the plan, defer a lower-risk engagement, document the change'],
   ['Plan hours exceed capacity','Narrow scope, co-source, or request resources, and inform the board'],
   ['The external auditor covers a process fully','Assess reliance and reduce hours while keeping assurance'],
   ['A process owner asks to postpone a high-risk engagement','Refuse the postponement or report it to the board'],
   ['A high risk has no coverage','State it in the plan with a treatment plan or documented risk acceptance']]},
 {'type':'p','t':'On who approves the plan, the answer is the board. On the first input to the plan, the answer is the risk assessment, not management requests. On how plan quality is measured, the answer is high-risk coverage and adherence to hours.'},
]

en_s4 = [
 {'type':'p','t':'An audit universe of 24 processes. Ranking produced 3 high-risk processes at 320 hours each and 8 medium at 160 hours each, with the rest low. Available delivery hours are 1,848, and a 5% contingency must be kept for unplanned work.'},
 {'type':'calc','title':'Matching the plan to capacity',
  'lines':[
   ['Available delivery hours','1,848'],
   ['Contingency for unplanned work (5%)','92 hours'],
   ['Available for planned engagements','1,756 hours'],
   ['3 high-risk processes × 320','960 hours'],
   ['Remaining after the high-risk work','796 hours'],
   ['Medium processes possible (796 ÷ 160)','4 engagements (640 hours)'],
   ['Remaining','156 hours'],
   ['High-risk coverage','100%'],
   ['Medium-risk coverage','4 of 8 = 50%'],
   ['Decision','Deliver the high-risk work and four medium engagements, and report four uncovered medium processes to the board with an alternative: 156 hours of co-sourcing']]},
 {'type':'note','t':'Note the contingency is taken before allocation, not after. A plan that consumes every hour leaves nothing for a board request, so requests end up displacing planned engagements with no decision made.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The plan is risk-based, not request-based.',
   'The audit universe is scored with documented weighted criteria.',
   'The contingency is deducted before allocation.',
   'The plan is matched to available hours, not theoretical hours.',
   'It is board-approved and refreshed quarterly.',
   'Uncovered high risks are explicitly reported.',
   'Coordination with others reduces duplication.',
   'Every material change is documented.']},
 {'type':'note','t':'Common mistakes: building the plan on management requests; ignoring emerging risk; exceeding capacity; not naming what is uncovered; and amending the plan verbally with no approval.'},
]

en_s6 = [
 {'type':'p','t':'A risk-based plan links the audit universe to risk and capacity: units are ranked with weighted criteria, hours are estimated, contingencies are deducted, the result is matched to available hours and approved by the board. What is not covered is said plainly, and the plan is refreshed when risks change rather than at year end.'},
 {'type':'ul','items':[
   'Risk drives selection.',
   'Criteria are documented so they can be discussed.',
   'Capacity sets the size.',
   'Uncovered risk is declared.',
   'The plan is a living document, not a fixed table.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What is the first plan input?','A risk assessment built on the register and the strategy'],
   ['How are units ranked?','By a documented weighted score open to discussion'],
   ['How is the contingency calculated?','A share of available hours deducted before allocation'],
   ['When is the plan amended?','On a new risk or changed priority, with board approval'],
   ['What is reported about non-coverage?','High risks not covered, the reason and the alternative'],
   ['How is others’ work used?','By assessing reliance to reduce duplication, not to remove assurance']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Available for planned engagements','Available hours − contingency − follow-up − management'],
   ['Weighted score','Sum of (criterion score × its weight)'],
   ['High-risk coverage','High risks covered ÷ total high risks'],
   ['Engagements possible','Available engagement hours ÷ average engagement hours']]},
]

mcq_ar = [
 {'q':'على أي أساس تُبنى الخطة السنوية؟',
  'opts':['طلبات الإدارة','تقييم المخاطر وكون المراجعة','توزيع متساوٍ على الإدارات','الميزانية المتاحة'],
  'a':1,
  'why':'الخطة القائمة على المخاطر تبدأ من كون المراجعة وتقييم المخاطر، ثم تُطابق بالساعات المتاحة.'},
 {'q':'متى يُخصم احتياطي المهام غير المخططة؟',
  'opts':['بعد التوزيع','قبل التوزيع من الساعات المتاحة','لا يُخصم','عند الحاجة فقط'],
  'a':1,
  'why':'الاحتياطي يُخصم أولًا، وإلا أُكلت الطلبات الطارئة من المهام المخططة بلا قرار.'},
 {'q':'خطر جديد عالي يظهر في منتصف السنة. الإجراء؟',
  'opts':['إضافته في خطة السنة القادمة','تعديل الخطة وتأجيل مهمة أقل خطرًا وتوثيق التعديل واعتماده','تنفيذها بلا تعديل','إهمالها'],
  'a':1,
  'why':'الخطة وثيقة حية؛ الخطر الجديد العالي يستدعي تعديلًا موثقًا معتمدًا من المجلس.'},
 {'q':'ما أفضل مقياس لجودة الخطة؟',
  'opts':['عدد المهام','نسبة تغطية المخاطر العالية والالتزام بالساعات','عدد التقارير','رضا الإدارة'],
  'a':1,
  'why':'قيمة الخطة في تغطية المخاطر العالية وتنفيذها ضمن الساعات، لا في عدد المهام.'},
 {'q':'٣ عمليات عالية المخاطر (٩٦٠ ساعة) والمتاح للمهام ١٬٧٥٦. كم عملية متوسطة (١٦٠ ساعة) تُنفَّذ؟',
  'opts':['٨','٤','٦','لا شيء'],
  'a':1,
  'why':'المتبقي ٧٩٦ ساعة ÷ ١٦٠ = ٤ عمليات، والباقي ١٥٦ ساعة يُعرض كبديل للمشاركة الخارجية.'},
 {'q':'طلب مالك عملية تأجيل مهمة عالية المخاطر. القرار؟',
  'opts':['قبول الطلب','رفض التأجيل أو إبلاغ المجلس','تنفيذ نصف المهمة','تأجيل بلا إبلاغ'],
  'a':1,
  'why':'تأجيل خطر عالي قرار حوكمة؛ يُرفض أو يُبلَّغ للمجلس، ولا يُترك لتقدير مالك العملية.'},
 {'q':'كيف تُستخدم المعايير الموزونة؟',
  'opts':['لاستبدال الحكم المهني','لتحويل الترتيب إلى درجة قابلة للمناقشة والتوثيق','لتقليل عدد المهام','لتبرير خطة جاهزة'],
  'a':1,
  'why':'الدرجة الموزونة تُوثّق الترتيب وتجعله قابلًا للمناقشة، ولا تُلغي الحكم المهني في الحالات الجديدة.'},
 {'q':'المراجع الخارجي يغطي عملية بالكامل. ما الإجراء؟',
  'opts':['إلغاء أي تأكيد داخلي عليها','تقييم إمكانية الاعتماد وتقليل الساعات مع الحفاظ على التأكيد','زيادة ساعاتها','تجاهل عمله'],
  'a':1,
  'why':'التنسيق يقلل الازدواج، لكن الاعتماد يحتاج تقييم كفاءة وموضوعية ونطاق وتوثيقًا.'},
]

en_mcq = [
 {'q':'What is the annual plan built on?',
  'opts':['Management requests','The risk assessment and the audit universe','An equal share per department','The available budget'],
  'a':1,
  'why':'A risk-based plan starts from the audit universe and risk assessment, then is matched to available hours.'},
 {'q':'When is the contingency for unplanned work deducted?',
  'opts':['After allocation','Before allocation, from available hours','It is not deducted','Only when needed'],
  'a':1,
  'why':'The contingency comes first; otherwise unplanned requests eat planned engagements with no decision made.'},
 {'q':'A new high risk appears mid-year. The action?',
  'opts':['Add it to next year’s plan','Amend the plan, defer a lower-risk engagement, document and approve the change','Deliver it without amending','Ignore it'],
  'a':1,
  'why':'The plan is a living document; a new high risk requires a documented amendment approved by the board.'},
 {'q':'What is the best measure of plan quality?',
  'opts':['Number of engagements','High-risk coverage and adherence to hours','Number of reports','Management satisfaction'],
  'a':1,
  'why':'The plan’s value lies in high-risk coverage delivered within the hours, not in the count of engagements.'},
 {'q':'3 high-risk processes (960 hours) and 1,756 hours available. How many 160-hour medium engagements fit?',
  'opts':['8','4','6','None'],
  'a':1,
  'why':'The remaining 796 hours ÷ 160 = 4 engagements, leaving 156 hours as an option for co-sourcing.'},
 {'q':'A process owner asks to postpone a high-risk engagement. The decision?',
  'opts':['Accept the request','Refuse the postponement or report it to the board','Do half the engagement','Postpone silently'],
  'a':1,
  'why':'Postponing a high risk is a governance decision: refused or reported to the board, not left to the owner.'},
 {'q':'How are weighted criteria used?',
  'opts':['To replace professional judgment','To turn ranking into a documented score open to discussion','To reduce the number of engagements','To justify a fixed plan'],
  'a':1,
  'why':'Weighted scoring documents and opens the ranking to discussion; it does not remove judgment on new situations.'},
 {'q':'The external auditor covers a process fully. The action?',
  'opts':['Drop all internal assurance on it','Assess reliance and reduce hours while keeping assurance','Increase its hours','Ignore their work'],
  'a':1,
  'why':'Coordination reduces duplication, but reliance requires assessed competence, objectivity and scope, documented.'},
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

d = {'slug':'c3-04','crumb_ar':'الجزء الثالث · القسم ب · الموضوع ٤','crumb_en':'Part 3 · Section B · Topic 4',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-04.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
