# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'متابعة خطط التصحيح وقبول المخاطر'
ar['sub'] = ('الجزء الثالث · القسم د — كيف تُتابع التوصيات حتى الإغلاق، وكيف يُتحقق من التنفيذ بالدليل لا بالإفادة، '
             'ومتى تُصعّد التوصيات المتأخرة، وكيف يُبلَّغ عن قبول المخاطر من الإدارة إلى المجلس '
             '(المعايير 11.5 و15.2).')

ar['tree'] = [
 {'t': 'المتابعة', 'kids': [
   'مالك وإجراء وموعد',
   'دليل تنفيذ لا إفادة',
   'إغلاق بمعيار واضح',
   'تتبع مركزي للتوصيات']},
 {'t': 'التوقيت', 'kids': [
   'تكرار حسب مستوى الخطر',
   'متابعة مبكرة للحرج',
   'متابعة بعد التنفيذ للتحقق',
   'تقرير دوري للمجلس']},
 {'t': 'التصعيد', 'kids': [
   'تأخر عن الموعد',
   'تنفيذ شكلي',
   'تكرار نفس الملاحظة',
   'رفض التنفيذ']},
 {'t': 'قبول المخاطر', 'kids': [
   'قرار إدارة لا مراجع',
   'مستوى مخوّل بصلاحية',
   'إبلاغ المجلس مكتوبًا',
   'توثيق الأثر والمدة']},
]

s1 = [
 {'type':'p','t':'التوصية التي لا تُتابع ليست توصية، بل ملاحظة في تقرير. والمتابعة ليست سؤال «هل نفّذتم؟» بل التحقق من أن الإجراء حدث فعلًا وأزال الخطر: يُطلب دليل، ويُختبر، ثم يُغلق. الإفادة وحدها ليست دليلًا.'},
 {'type':'p','t':'وهناك حد لا يجوز تجاوزه: المراجع يوصي ويتابع، والإدارة تنفّذ أو تقبل المخاطرة. القبول قرار إداري لا يصنعه المراجع، ولا يمر صامتًا: يُوثّق ويُبلَّغ للمستوى المخوّل، وهو في الغالب المجلس إذا كان الخطر جوهريًا.'},
 {'type':'note','t':'قاعدة: الإغلاق يحتاج دليلًا لا إفادة، وقبول المخاطرة قرار إداري يُبلَّغ ولا يُخفى.'},
]

s2 = [
 {'type':'h','t':'١) دورة المتابعة'},
 {'type':'table','title':'من يفعل ماذا',
  'head':['الخطوة','المسؤول'],
  'rows':[
   ['تنفيذ الإجراء','مالك العملية'],
   ['تقديم دليل التنفيذ','مالك العملية'],
   ['التحقق والإغلاق','المراجعة الداخلية'],
   ['تقرير الحالة','المراجعة الداخلية للمجلس'],
   ['قبول المخاطرة عند الرفض','الإدارة المخوّلة + إبلاغ المجلس']]},
 {'type':'p','t':'تكرار المتابعة يتبع مستوى الخطر: التوصيات الحرجة تُتابع بعد أسابيع، والمتوسطة ربع سنويًا، والمنخفضة مع التقرير السنوي. والتوصية التي تُتابع مرة واحدة في السنة تفقد معناها إذا كانت مخاطرها عالية.'},
 {'type':'h','t':'٢) ما يُعد دليلًا'},
 {'type':'ul','items':[
   'سياسة أو إجراء معتمد ومنشور.',
   'لقطة من النظام تُظهر الضابط يعمل.',
   'عينة اختبار أُعيد تنفيذها بنتيجة سليمة.',
   'محضر اجتماع أو قرار إداري.',
   'تقرير تدريب أو قائمة حضور.',
   'إشعار من نظام يعمل تلقائيًا.']},
 {'type':'p','t':'التنفيذ الشكلي شائع: سياسة مكتوبة بلا تطبيق، أو ضابط أُضيف ثم عُطّل. لذلك يُختبر الإجراء كما تُختبر الضوابط: هل يعمل الآن؟ وهل يعمل عند الضغط؟'},
 {'type':'h','t':'٣) التصعيد'},
 {'type':'table','title':'الحالة والإجراء',
  'head':['الحالة','الإجراء'],
  'rows':[
   ['تأخر عن الموعد بأسبوعين','تذكير مكتوب لمالك العملية'],
   ['تأخر جوهري أو تكرار','إبلاغ الإدارة العليا'],
   ['تأخر في خطر عالٍ','إبلاغ لجنة المراجعة'],
   ['تنفيذ شكلي','رفض الإغلاق وتوثيق السبب'],
   ['رفض التنفيذ مع قبول المخاطرة','توثيق القبول وإبلاغ المجلس']]},
 {'type':'h','t':'٤) قبول المخاطر'},
 {'type':'p','t':'قبول المخاطرة يعني أن الإدارة قررت تحمّل الخطر بدل معالجته، وهي قرار مشروع إذا كان في مستوى صلاحيتها وداخل شهية المخاطر. لكن المراجع لا يقبله بدلًا عنها، ولا يتركه بلا إبلاغ: يُوثّق القرار والمبرر والمدة، ويُبلَّغ للمجلس أو من ينوب عنه.'},
 {'type':'table','title':'شروط قبول مخاطرة مقبول',
  'head':['الشرط','السبب'],
  'rows':[
   ['صادر من مستوى مخوّل','الصلاحية تحدد من يتحمل الخطر'],
   ['داخل شهية المخاطر','خارجها يحتاج قرار مجلس'],
   ['موثق مع المبرر','ليُفهم لاحقًا لا ليُنسى'],
   ['محدد المدة','القبول الدائم ليس قبولًا'],
   ['مبلَّغ للمجلس','الحوكمة تحتاج علمًا لا افتراضًا']]},
]

s3 = [
 {'type':'p','t':'الأسئلة هنا مواقف إغلاق وتصعيد. المفتاح: هل يوجد دليل؟ هل التأخر جوهري؟ وهل القبول صادر من مستوى مخوّل ومُبلَّغ؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['مالك العملية يقول «نفّذنا» بلا دليل','لا إغلاق قبل التحقق بالدليل'],
   ['سياسة أُصدرت لكن لا تُطبّق','رفض الإغلاق وتوثيق الفجوة وإعادة التوصية'],
   ['توصية عالية الخطر متأخرة ثلاثة أشهر','إبلاغ لجنة المراجعة'],
   ['الإدارة تقبل مخاطرة عالية','توثيق القبول وإبلاغ المجلس'],
   ['توصية أُغلقت وتكررت الملاحظة','مراجعة السبب الجذري لا الإجراء'],
   ['طلب إغلاق مجموعة توصيات قبل نهاية السنة','رفض الإغلاق الشكلي والالتزام بمعيار الإغلاق']]},
 {'type':'p','t':'في أسئلة «من يغلق التوصية؟» الجواب: المراجعة الداخلية تتحقق وتغلق، والإدارة تنفّذ. وفي «من يقبل المخاطرة؟» الجواب: الإدارة المخوّلة، ويُبلَّغ المجلس.'},
]

s4 = [
 {'type':'p','t':'سجل التوصيات فيه ٤٥ توصية مفتوحة: ١٥ عالية الخطر، ٢٠ متوسطة، ١٠ منخفضة. متوسط زمن التحقق ١٫٥ ساعة للتوصية، ومتاح للمتابعة ٦٠ ساعة في الربع، والتأخر الحالي: ٦ توصيات عالية تجاوزت موعدها.'},
 {'type':'calc','title':'ساعات المتابعة وأولويتها',
  'lines':[
   ['إجمالي التوصيات المفتوحة','٤٥'],
   ['عالية الخطر','١٥'],
   ['متوسطة','٢٠'],
   ['منخفضة','١٠'],
   ['الساعات المتاحة للمتابعة في الربع','٦٠'],
   ['ساعات التحقق المطلوبة للكل (٤٥ × ١٫٥)','٦٧٫٥ ساعة'],
   ['المطلوب للعالية فقط (١٥ × ١٫٥)','٢٢٫٥ ساعة'],
   ['المتأخرة عالية الخطر','٦ توصيات (٩ ساعات)'],
   ['القرار','التحقق من ٦ المتأخرة فورًا (٩ ساعات)، ثم بقية العالية (١٣٫٥)، ثم المتوسطة بالأولوية الزمنية؛ إبلاغ اللجنة بالمتأخرات']]},
 {'type':'note','t':'المتابعة أيضًا تحتاج ترتيبًا مخاطريًا: توزيع الساعات بالتساوي على ٤٥ توصية يعني أن المتأخرة الحرجة تنتظر. الأولوية للخطر لا للتاريخ.'},
]

s5 = [
 {'type':'ul','items':[
   'الإغلاق بدليل لا بإفادة.',
   'الإدارة تنفّذ والمراجعة تتحقق وتغلق.',
   'تكرار المتابعة يتبع مستوى الخطر.',
   'التنفيذ الشكلي يُرفض إغلاقه.',
   'التأخر الجوهري يُصعّد للإدارة ثم للجنة.',
   'قبول المخاطرة قرار إدارة مخوّلة موثق ومحدد المدة.',
   'قبول المخاطرة يُبلَّغ للمجلس.',
   'تكرار الملاحظة يستدعي مراجعة السبب الجذري.']},
 {'type':'note','t':'أخطاء شائعة: الإغلاق بناء على رسالة بريد؛ إغلاق جماعي قبل نهاية السنة؛ ترك قبول مخاطرة بلا إبلاغ؛ وعدم إعادة تقييم توصية تأخرت طويلًا.'},
]

s6 = [
 {'type':'p','t':'المتابعة تُغلق الحلقة: توصية بمالك وموعد، دليل تنفيذ، تحقق مستقل، وإغلاق بمعيار واضح. والتأخر يُصعّد بحسب مستوى الخطر. وقبول المخاطرة قرار إداري مخوّل وموثق ومحدد المدة، يُبلَّغ للمجلس ولا يُترك صامتًا.'},
 {'type':'ul','items':[
   'الدليل قبل الإغلاق.',
   'الترتيب بحسب الخطر.',
   'التصعيد مسار محدد.',
   'القبول قرار إدارة لا مراجع.',
   'التكرار إشارة إلى سبب جذري.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما شرط الإغلاق؟','دليل تنفيذ تم التحقق منه'],
   ['من يغلق؟','المراجعة الداخلية بعد التحقق'],
   ['كيف يُرتَّب جدول المتابعة؟','بحسب مستوى الخطر لا بالتاريخ'],
   ['متى يُصعّد؟','تأخر جوهري، تنفيذ شكلي، أو خطر عالٍ متأخر'],
   ['من يقبل المخاطرة؟','الإدارة المخوّلة داخل شهية المخاطر'],
   ['ماذا يُبلَّغ للمجلس؟','قبول المخاطر الجوهرية وحالة التوصيات الحرجة']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['نسبة الإغلاق','التوصيات المغلقة ÷ التوصيات المستحقة'],
   ['ساعات التحقق','عدد التوصيات × متوسط زمن التحقق'],
   ['نسبة التأخر','المتأخرة ÷ إجمالي المفتوحة'],
   ['متوسط زمن الإغلاق','مجموع أيام الإغلاق ÷ عدد المغلقة']]},
]

en = {}
en['title'] = 'Follow-up on action plans and risk acceptance'
en['sub'] = ('Part 3 · Section D — how recommendations are followed to closure, how implementation is verified by '
             'evidence rather than assertion, when overdue actions are escalated, and how management’s acceptance '
             'of risk is reported to the board (Standards 11.5 and 15.2).')

en['tree'] = [
 {'t': 'Follow-up', 'kids': [
   'An owner, an action and a date',
   'Evidence, not assertion',
   'Closure on a defined criterion',
   'A central recommendation tracker']},
 {'t': 'Timing', 'kids': [
   'Frequency by risk level',
   'Early follow-up on critical items',
   'Post-implementation verification',
   'Periodic reporting to the board']},
 {'t': 'Escalation', 'kids': [
   'Missing the date',
   'Cosmetic implementation',
   'A repeat finding',
   'Refusal to implement']},
 {'t': 'Risk acceptance', 'kids': [
   'A management decision, not the auditor’s',
   'Made at an authorized level',
   'Reported to the board in writing',
   'Effect and duration documented']},
]

en_s1 = [
 {'type':'p','t':'A recommendation that is not followed up is not a recommendation; it is a note in a report. Follow-up is not asking “did you do it?” but confirming that the action happened and removed the risk: evidence is requested, tested, and then the item is closed. An assertion alone is not evidence.'},
 {'type':'p','t':'There is also a line that must not be crossed: the auditor recommends and follows up, management implements or accepts the risk. Acceptance is a management decision the auditor does not make, and it does not pass silently: it is documented and reported to the authorized level, usually the board when the risk is significant.'},
 {'type':'note','t':'Rule: closure needs evidence, not assertion, and risk acceptance is a management decision that is reported, not hidden.'},
]

en_s2 = [
 {'type':'h','t':'1) The follow-up cycle'},
 {'type':'table','title':'Who does what',
  'head':['Step','Responsible'],
  'rows':[
   ['Implement the action','The process owner'],
   ['Provide evidence of implementation','The process owner'],
   ['Verify and close','Internal audit'],
   ['Report status','Internal audit to the board'],
   ['Accept the risk if refused','Authorized management plus board reporting']]},
 {'type':'p','t':'Follow-up frequency follows risk level: critical actions are reviewed within weeks, medium ones quarterly, low ones with the annual report. An action followed once a year loses its meaning when the underlying risk is high.'},
 {'type':'h','t':'2) What counts as evidence'},
 {'type':'ul','items':[
   'An approved and published policy or procedure.',
   'A system screenshot showing the control operating.',
   'A re-performed test sample with a clean result.',
   'Minutes of a meeting or a management decision.',
   'A training report or attendance list.',
   'A notification produced automatically by a system.']},
 {'type':'p','t':'Cosmetic implementation is common: a written policy that is not applied, or a control added and then switched off. So implementation is tested like a control: does it work now, and does it work under pressure?'},
 {'type':'h','t':'3) Escalation'},
 {'type':'table','title':'Situation and action',
  'head':['Situation','Action'],
  'rows':[
   ['Two weeks past the date','A written reminder to the owner'],
   ['A material delay or repetition','Report to senior management'],
   ['A delay on a high risk','Report to the audit committee'],
   ['Cosmetic implementation','Refuse closure and document why'],
   ['Refusal with risk acceptance','Document the acceptance and report to the board']]},
 {'type':'h','t':'4) Risk acceptance'},
 {'type':'p','t':'Accepting a risk means management decided to carry it instead of treating it, which is legitimate when it sits within their authority and within risk appetite. The auditor neither accepts it on their behalf nor leaves it unreported: the decision, the rationale and the duration are documented and reported to the board or its delegate.'},
 {'type':'table','title':'Conditions of valid acceptance',
  'head':['Condition','Reason'],
  'rows':[
   ['Issued at an authorized level','Authority determines who carries the risk'],
   ['Within risk appetite','Outside it requires a board decision'],
   ['Documented with rationale','So it is understood later, not forgotten'],
   ['Time-bound','Permanent acceptance is not acceptance'],
   ['Reported to the board','Governance needs knowledge, not assumption']]},
]

en_s3 = [
 {'type':'p','t':'Questions here are closure and escalation situations. The key: is there evidence, is the delay material, and is the acceptance issued at an authorized level and reported?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['The owner says “we did it” with no evidence','No closure before verification'],
   ['A policy is issued but not applied','Refuse closure, document the gap, re-raise the recommendation'],
   ['A high-risk action is three months late','Report to the audit committee'],
   ['Management accepts a high risk','Document the acceptance and report it to the board'],
   ['An action was closed and the finding recurred','Review the root cause, not the action'],
   ['A request to close a batch before year end','Refuse cosmetic closure and apply the closure criterion']]},
 {'type':'p','t':'On who closes a recommendation, the answer is internal audit verifies and closes while management implements. On who accepts risk, the answer is authorized management, with the board informed.'},
]

en_s4 = [
 {'type':'p','t':'The recommendation log holds 45 open items: 15 high risk, 20 medium, 10 low. Average verification time is 1.5 hours per item, 60 follow-up hours are available this quarter, and 6 high-risk items are past their dates.'},
 {'type':'calc','title':'Follow-up hours and priority',
  'lines':[
   ['Total open recommendations','45'],
   ['High risk','15'],
   ['Medium','20'],
   ['Low','10'],
   ['Follow-up hours available this quarter','60'],
   ['Hours needed for all (45 × 1.5)','67.5 hours'],
   ['Hours needed for high risk only (15 × 1.5)','22.5 hours'],
   ['Overdue high-risk items','6 items (9 hours)'],
   ['Decision','Verify the 6 overdue items first (9 hours), then the remaining high-risk items (13.5), then medium by age; report overdue items to the committee']]},
 {'type':'note','t':'Follow-up also needs risk ordering: spreading 60 hours evenly across 45 items means the overdue critical ones wait. Priority follows risk, not the calendar.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Closure rests on evidence, not assertion.',
   'Management implements; internal audit verifies and closes.',
   'Follow-up frequency follows risk level.',
   'Cosmetic implementation is not closed.',
   'Material delay escalates to management, then the committee.',
   'Risk acceptance is an authorized, documented, time-bound management decision.',
   'Risk acceptance is reported to the board.',
   'A repeat finding calls for root cause review.']},
 {'type':'note','t':'Common mistakes: closing on an email; batch-closing before year end; leaving a risk acceptance unreported; and never re-assessing a long-overdue action.'},
]

en_s6 = [
 {'type':'p','t':'Follow-up closes the loop: an action with an owner and a date, evidence of implementation, independent verification and closure on a clear criterion. Delay is escalated by risk level. Risk acceptance is an authorized, documented, time-bound management decision reported to the board, never left silent.'},
 {'type':'ul','items':[
   'Evidence before closure.',
   'Order by risk.',
   'Escalation has a defined path.',
   'Acceptance is management’s decision, not the auditor’s.',
   'Repetition points to a root cause.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What is required for closure?','Verified evidence of implementation'],
   ['Who closes?','Internal audit after verification'],
   ['How is the follow-up schedule ordered?','By risk level, not by date'],
   ['When is escalation triggered?','Material delay, cosmetic implementation, or an overdue high risk'],
   ['Who accepts risk?','Authorized management within risk appetite'],
   ['What is reported to the board?','Significant risk acceptance and the status of critical recommendations']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Closure rate','Closed recommendations ÷ recommendations due'],
   ['Verification hours','Number of items × average verification time'],
   ['Overdue rate','Overdue items ÷ total open'],
   ['Average closure time','Total closure days ÷ number closed']]},
]

mcq_ar = [
 {'q':'ما شرط إغلاق التوصية؟',
  'opts':['إفادة مالك العملية','دليل تنفيذ تم التحقق منه','موافقة المدير المالي','مرور سنة'],
  'a':1,
  'why':'الإغلاق مهني مبني على دليل يُختبر، لا على إفادة شفهية أو بريد إلكتروني.'},
 {'q':'من ينفّذ التوصية ومن يغلقها؟',
  'opts':['المراجع ينفّذ ويغلق','الإدارة تنفّذ والمراجعة تتحقق وتغلق','المجلس ينفّذ','الإدارة تغلق بلا تحقق'],
  'a':1,
  'why':'الفصل بين التنفيذ والتحقق شرط موضوعية: الإدارة تنفّذ، والمراجعة تتحقق وتغلق.'},
 {'q':'توصية عالية الخطر متأخرة ثلاثة أشهر. الإجراء؟',
  'opts':['الانتظار','إبلاغ لجنة المراجعة','إغلاقها','تخفيض تصنيفها'],
  'a':1,
  'why':'تأخر خطر عالٍ مسألة حوكمة تُبلَّغ للجنة المراجعة، لا تُترك للمتابعة الدورية.'},
 {'q':'سياسة أُصدرت لكنها لا تُطبّق. هل تُغلق التوصية؟',
  'opts':['نعم لأن السياسة موجودة','لا، لأن التنفيذ شكلي ويُختبر التطبيق','نعم بعد ستة أشهر','حسب رأي الإدارة'],
  'a':1,
  'why':'وجود الوثيقة ليس تنفيذًا؛ يُختبر التطبيق فعليًا، ويُرفض الإغلاق عند التنفيذ الشكلي.'},
 {'q':'ما شروط قبول المخاطرة الصحيح؟',
  'opts':['قرار المراجع','قرار إدارة مخوّلة داخل الشهية، موثق ومحدد المدة ومبلَّغ للمجلس','قرار مالك العملية وحده','إهمال التوصية'],
  'a':1,
  'why':'القبول قرار إداري بصلاحية ومبرر ومدة وإبلاغ؛ ولا يصنعه المراجع.'},
 {'q':'كيف يُرتَّب جدول المتابعة؟',
  'opts':['بالتاريخ','بحسب مستوى الخطر','أبجديًا','حسب رغبة الإدارة'],
  'a':1,
  'why':'الترتيب المخاطري يضمن معالجة الحرجة أولًا، وتوزيع الساعات بالتساوي يؤخرها.'},
 {'q':'توصية أُغلقت ثم تكررت الملاحظة. ما الاستنتاج؟',
  'opts':['التوصية كانت صحيحة والإدارة أهملت','السبب الجذري لم يُعالج','المراجع أخطأ','لا شيء'],
  'a':1,
  'why':'تكرار الملاحظة يعني أن الإجراء عالج العَرَض لا السبب؛ فيُعاد تحليل السبب الجذري.'},
 {'q':'ما الذي يُبلَّغ للمجلس بشأن المخاطر؟',
  'opts':['كل التفاصيل التشغيلية','قبول المخاطر الجوهرية وحالة التوصيات الحرجة','أسماء المقصرين','عدد المهام'],
  'a':1,
  'why':'المجلس يحتاج علمًا بالمخاطر المقبولة وحالة الحرجة، لا تفاصيل تشغيلية أو أسماء.'},
]

en_mcq = [
 {'q':'What is required to close a recommendation?',
  'opts':['The owner’s assertion','Verified evidence of implementation','CFO approval','One year passing'],
  'a':1,
  'why':'Closure is a professional judgment resting on tested evidence, not a verbal or emailed assertion.'},
 {'q':'Who implements and who closes?',
  'opts':['The auditor implements and closes','Management implements; internal audit verifies and closes','The board implements','Management closes without verification'],
  'a':1,
  'why':'Separating implementation from verification protects objectivity: management acts, audit verifies and closes.'},
 {'q':'A high-risk action is three months late. The action?',
  'opts':['Wait','Report to the audit committee','Close it','Downgrade its rating'],
  'a':1,
  'why':'An overdue high risk is a governance matter reported to the audit committee, not left to routine follow-up.'},
 {'q':'A policy is issued but not applied. Is the recommendation closed?',
  'opts':['Yes, the policy exists','No, because implementation is cosmetic and application must be tested','Yes after six months','Depends on management'],
  'a':1,
  'why':'A document is not implementation; application is tested and cosmetic implementation is refused closure.'},
 {'q':'What are the conditions of valid risk acceptance?',
  'opts':['The auditor decides','Authorized management within appetite, documented, time-bound and reported to the board','The process owner alone decides','Ignoring the recommendation'],
  'a':1,
  'why':'Acceptance needs authority, rationale, duration and board reporting; the auditor does not make it.'},
 {'q':'How is the follow-up schedule ordered?',
  'opts':['By date','By risk level','Alphabetically','By management preference'],
  'a':1,
  'why':'Risk ordering ensures critical items are handled first; equal allocation delays them.'},
 {'q':'A closed recommendation recurs. What is the conclusion?',
  'opts':['The recommendation was right and management failed','The root cause was not addressed','The auditor erred','Nothing'],
  'a':1,
  'why':'Recurrence means the action treated the symptom, not the cause, so root cause analysis is repeated.'},
 {'q':'What is reported to the board about risk?',
  'opts':['All operational detail','Significant risk acceptance and the status of critical recommendations','Names of underperformers','Engagement counts'],
  'a':1,
  'why':'The board needs knowledge of accepted risks and critical action status, not operational detail or names.'},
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

d = {'slug':'c3-07','crumb_ar':'الجزء الثالث · القسم د · الموضوع ٧','crumb_en':'Part 3 · Section D · Topic 7',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-07.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
