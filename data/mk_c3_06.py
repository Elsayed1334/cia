# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'توصيل النتائج وتقارير المراجعة'
ar['sub'] = ('الجزء الثالث · القسم د — كيف تُصاغ النتيجة (المعيار والحالة والسبب والأثر)، وكيف يُكتب تقرير '
             'دقيق وموضوعي وواضح وقابل للتنفيذ، وكيف يُناقش مع الإدارة ويُوزّع، وكيف تُصحَّح الأخطاء '
             'والسهو بعد الإصدار (المعايير 11.3 و11.4 و15.1).')

ar['tree'] = [
 {'t': 'النتيجة', 'kids': [
   'المعيار: ما ينبغي أن يكون',
   'الحالة: ما هو فعليًا',
   'السبب الجذري لا العَرَض',
   'الأثر: خطر مقاس لا وصف']},
 {'t': 'التقرير', 'kids': [
   'دقيق وموضوعي وواضح وموجز',
   'بنّاء وموقوت ومكتمل',
   'مصنّف بحسب المخاطر',
   'بلا صفات انطباعية أو لوم']},
 {'t': 'التوصية', 'kids': [
   'قابلة للتنفيذ ومحددة',
   'موجهة لمن يملك القرار',
   'خطة عمل بمالك وموعد',
   'بديل مقبول من الإدارة']},
 {'t': 'الدورة', 'kids': [
   'مسودة ومناقشة للدقة',
   'رد الإدارة وخطة العمل',
   'إصدار وتوزيع محدد',
   'تصحيح الأخطاء والسهو']},
]

s1 = [
 {'type':'p','t':'التقرير ليس سجلًا لما فعله الفريق، بل وسيلة لتغيير قرار. كل ما لا يخدم هذا الهدف يُحذف: الوصف الطويل للعمل، والتفاصيل التي لا تُغيّر حكمًا، والصفات الانطباعية مثل «ضعف واضح» أو «إهمال». ما يبقى: ما ينبغي أن يكون، وما هو كائن، ولماذا، وما الخطر، وما العمل.'},
 {'type':'p','t':'التقرير الجيد يُقرأ من الإدارة العليا في دقائق ويُفهم، ويُقرأ من مالك العملية فيجد فيه ما يستطيع تنفيذه. وإذا احتاج قارئ إلى شرح شفهي لفهم النتيجة، فالتقرير ناقص لا القارئ.'},
 {'type':'note','t':'قاعدة: نتيجة بلا معيار غير قابلة للحكم، وبلا أثر غير قابلة للترتيب، وبلا مالك غير قابلة للتنفيذ.'},
]

s2 = [
 {'type':'h','t':'١) بنية النتيجة'},
 {'type':'table','title':'عناصر النتيجة الأربعة',
  'head':['العنصر','السؤال','مثال صياغة'],
  'rows':[
   ['المعيار','ما ينبغي أن يكون؟','السياسة تتطلب اعتماد أمر شراء قبل الصرف'],
   ['الحالة','ما هو الواقع؟','١٤ من ٦٠ أمرًا صُرف بلا اعتماد'],
   ['السبب','لماذا حدث؟','تجاوز النظام عند ضغط الوقت بلا رقابة بديلة'],
   ['الأثر','ما الخطر؟','٤٢٠ ألف ريال صُرفت بلا اعتماد مسبق']]},
 {'type':'p','t':'السبب هو ما يجعل التوصية ممكنة: إذا كتبت «ضعف التزام» فالتوصية ستكون «التزم»، وهي توصية بلا فعل. أما إذا كتبت «تجاوز النظام بلا رقابة بديلة عند ضغط الوقت» فالتوصية تصبح واضحة: ضابط بديل موثق عند التجاوز.'},
 {'type':'h','t':'٢) صفات التقرير'},
 {'type':'table','title':'ما يُقاس في التقرير',
  'head':['الصفة','معناها العملي'],
  'rows':[
   ['دقيق','كل رقم واسم وتاريخ مُتحقق منه'],
   ['موضوعي','بلا لوم ولا مبالغة ولا تحيّز'],
   ['واضح','لغة مباشرة بلا مصطلحات زائدة'],
   ['موجز','كل جملة تخدم قرارًا'],
   ['بنّاء','يقدّم حلًا لا شكوى'],
   ['موقوت','يصدر حين يمكن التصرف لا بعد فوات الأوان'],
   ['مكتمل','يشمل الأهداف والنطاق والنتائج والاستنتاج']]},
 {'type':'h','t':'٣) التوصيات وخطط العمل'},
 {'type':'ul','items':[
   'التوصية تُخاطب من يملك القرار والموارد.',
   'تُحدَّد الإجراءات لا النتائج العامة.',
   'تُقدَّر التكلفة مقابل الفائدة عند اللزوم.',
   'تُرفق خطة عمل الإدارة: إجراء، مالك، موعد.',
   'البديل المقبول من الإدارة يُوثّق مع قبول المخاطر إن لزم.']},
 {'type':'p','t':'التوصية الضعيفة تُنتج متابعة ضعيفة: «تعزيز الرقابة» لا يمكن قياس تنفيذها، أما «إضافة اعتماد إلكتروني لأوامر الشراء فوق ٥٠ ألفًا قبل الصرف، مالك: مدير المشتريات، الموعد: ٣١ مارس» فيمكن متابعتها وإغلاقها.'},
 {'type':'h','t':'٤) الدورة من المسودة إلى التوزيع'},
 {'type':'table','title':'المراحل',
  'head':['المرحلة','الغرض'],
  'rows':[
   ['مسودة','صياغة النتائج والاستنتاج'],
   ['مناقشة مع مالك العملية','التحقق من دقة الوقائع والسياق'],
   ['رد الإدارة','خطة عمل موثقة بمالك وموعد'],
   ['إصدار نهائي','اعتماد وإصدار وتوزيع محدد'],
   ['تصحيح','إصدار نسخة مصححة عند خطأ جوهري']]},
 {'type':'p','t':'الأخطاء والسهو بعد الإصدار ليست كارثة إذا عُولجت: يُصدر تصحيح ويُوزّع على كل من تلقى التقرير الأصلي، ويُوثّق ما تغيّر ولماذا. الخطأ الحقيقي هو تركه دون تصحيح بعد اكتشافه.'},
]

s3 = [
 {'type':'p','t':'الأسئلة تُعطى كصياغة نتيجة أو كموقف بعد الإصدار. المفتاح: هل النتيجة مبنية على معيار وأثر؟ هل التوصية قابلة للتنفيذ؟ وهل عُولج الخطأ بالتوزيع الصحيح؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['نتيجة مكتوبة «إهمال في الصرف»','إعادة صياغة بمعيار وحالة وسبب وأثر مقاس'],
   ['الإدارة تعترض على وقائع','مناقشة قبل الإصدار للتحقق وتصحيح ما يثبت خطؤه'],
   ['الإدارة ترفض التوصية وتقبل المخاطرة','توثيق القبول ورفعه للمستوى المخوّل'],
   ['خطأ رقمي اكتُشف بعد الإصدار','تصحيح وتوزيع على كل المستلمين وتوثيق'],
   ['نتيجة جوهرية أثناء المهمة','إبلاغ فوري شفهي ثم مكتوب، لا انتظار التقرير'],
   ['طلب إدارة بحذف نتيجة','رفض الحذف؛ يجوز تعديل الصياغة إذا ثبت خطأ وقائعي']]},
 {'type':'p','t':'في أسئلة «ما أول ما يُتحقق منه في التقرير؟» الجواب: دقة الوقائع. وفي «إلى من يُوزّع؟» الجواب: من يملك التصرف ومن يجب إبلاغه وفق الميثاق والسياسة، لا كل المنشأة.'},
]

s4 = [
 {'type':'p','t':'مراجعة داخلية أصدرت مسودة تقرير فيها ١٢ نتيجة. المراجعة الإشرافية وجدت: ٤ نتائج بلا معيار مكتوب، ٣ بلا أثر مقاس، ٥ توصيات بلا مالك محدد، ونتيجتان بلا موعد.'},
 {'type':'calc','title':'قياس اكتمال التقرير قبل الإصدار',
  'lines':[
   ['عدد النتائج','١٢'],
   ['نتائج بلا معيار','٤ (٣٣٪)'],
   ['نتائج بلا أثر مقاس','٣ (٢٥٪)'],
   ['توصيات بلا مالك','٥ (٤٢٪)'],
   ['توصيات بلا موعد','٢ (١٧٪)'],
   ['نتائج مكتملة العناصر الأربعة','١٢ − ٤ − ٣ = ٥ نتائج (٤٢٪)'],
   ['توصيات قابلة للمتابعة','١٢ − ٥ − ٢ = ٥ توصيات (٤٢٪)'],
   ['القرار','إعادة المسودة إلى الفريق: استكمال المعيار والأثر لكل نتيجة، وتحديد مالك وموعد لكل توصية قبل الإصدار']]},
 {'type':'note','t':'لاحظ أن المشكلة ليست في عدد النتائج بل في قابليتها للاستخدام: تقرير بـ١٢ نتيجة غير قابلة للمتابعة أسوأ من تقرير بـ٥ نتائج مكتملة، لأن الأول يُنتج متابعة وهمية.'},
]

s5 = [
 {'type':'ul','items':[
   'النتيجة = معيار + حالة + سبب + أثر.',
   'السبب الجذري يجعل التوصية ممكنة.',
   'التقرير: دقيق، موضوعي، واضح، موجز، بنّاء، موقوت، مكتمل.',
   'التوصية محددة وموجهة لمن يملك القرار.',
   'خطة العمل: إجراء ومالك وموعد.',
   'الوقائع تُناقش قبل الإصدار.',
   'الأخطاء تُصحَّح بتوزيع على كل المستلمين.',
   'التوزيع وفق الميثاق والسياسة لا على أوسع نطاق.']},
 {'type':'note','t':'أخطاء شائعة: صفات انطباعية بدل أثر مقاس؛ توصيات عامة؛ إصدار بلا مناقشة؛ حذف نتيجة بناء على طلب؛ وتصحيح خطأ بلا إبلاغ المستلمين الأصليين.'},
]

s6 = [
 {'type':'p','t':'التقرير أداة تغيير: نتيجة مبنية على معيار وحالة وسبب وأثر، وتوصية محددة بمالك وموعد، وتقرير دقيق وموضوعي وواضح يصدر في وقته بعد التحقق من الوقائع. والأخطاء تُصحَّح وتُوزّع، لا تُترك ولا تُخفى.'},
 {'type':'ul','items':[
   'بلا معيار لا حكم.',
   'بلا أثر لا ترتيب.',
   'بلا مالك لا تنفيذ.',
   'بلا مناقشة لا دقة.',
   'بلا تصحيح لا مصداقية.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما عناصر النتيجة؟','المعيار والحالة والسبب والأثر'],
   ['ما صفات التقرير؟','دقيق، موضوعي، واضح، موجز، بنّاء، موقوت، مكتمل'],
   ['ما شرط التوصية؟','محددة وقابلة للتنفيذ وموجهة لمن يملك القرار'],
   ['ما شرط خطة العمل؟','إجراء ومالك وموعد'],
   ['متى يُناقش التقرير؟','قبل الإصدار للتحقق من الوقائع'],
   ['ماذا عند خطأ بعد الإصدار؟','تصحيح وتوزيع على كل المستلمين وتوثيق'],
   ['ماذا عند رفض الإدارة؟','توثيق الرفض وقبول المخاطر ورفعه للمستوى المخوّل']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['نسبة النتائج المكتملة','النتائج بأربعة عناصر ÷ إجمالي النتائج'],
   ['نسبة التوصيات القابلة للمتابعة','التوصيات بمالك وموعد ÷ إجمالي التوصيات'],
   ['الأثر المقاس','القيمة المعرضة × نسبة الحالات المخالفة'],
   ['زمن الإصدار','تاريخ التقرير − تاريخ انتهاء العمل الميداني']]},
]

en = {}
en['title'] = 'Communicating results and audit reporting'
en['sub'] = ('Part 3 · Section D — how a finding is framed (criteria, condition, cause, effect), how a report is '
             'made accurate, objective, clear and actionable, how it is discussed and distributed, and how '
             'errors and omissions are corrected after issue (Standards 11.3, 11.4 and 15.1).')

en['tree'] = [
 {'t': 'The finding', 'kids': [
   'Criteria: what should be',
   'Condition: what is',
   'Root cause, not symptom',
   'Effect: measured risk, not description']},
 {'t': 'The report', 'kids': [
   'Accurate, objective, clear, concise',
   'Constructive, timely, complete',
   'Ranked by risk',
   'No adjectives or blame']},
 {'t': 'The recommendation', 'kids': [
   'Actionable and specific',
   'Addressed to whoever decides',
   'An action plan with owner and date',
   'An agreed alternative is documented']},
 {'t': 'The cycle', 'kids': [
   'Draft and discussion for accuracy',
   'Management response and action plan',
   'Issue and defined distribution',
   'Correcting errors and omissions']},
]

en_s1 = [
 {'type':'p','t':'A report is not a record of what the team did; it is a means of changing a decision. Everything that does not serve that is cut: the long description of work, detail that changes no judgment, and adjectives such as “clearly weak” or “negligent”. What stays: what should be, what is, why, what the risk is, and what to do.'},
 {'type':'p','t':'A good report is read by senior management in minutes and understood, and read by the process owner who finds in it something they can act on. If a reader needs a verbal explanation to understand a finding, the report is incomplete, not the reader.'},
 {'type':'note','t':'Rule: a finding without criteria cannot be judged, without effect cannot be ranked, and without an owner cannot be implemented.'},
]

en_s2 = [
 {'type':'h','t':'1) The structure of a finding'},
 {'type':'table','title':'The four elements',
  'head':['Element','Question','Example wording'],
  'rows':[
   ['Criteria','What should be?','Policy requires purchase order approval before payment'],
   ['Condition','What is?','14 of 60 orders were paid without approval'],
   ['Cause','Why did it happen?','The system was overridden under time pressure with no alternative control'],
   ['Effect','What is the risk?','SAR 420,000 paid without prior approval']]},
 {'type':'p','t':'The cause is what makes a recommendation possible: writing “weak compliance” produces the recommendation “comply”, which is no action. Writing “the system was overridden with no alternative control under time pressure” makes the recommendation obvious: a documented alternative control when overriding.'},
 {'type':'h','t':'2) Report attributes'},
 {'type':'table','title':'What a report is measured on',
  'head':['Attribute','Practical meaning'],
  'rows':[
   ['Accurate','Every figure, name and date verified'],
   ['Objective','No blame, exaggeration or bias'],
   ['Clear','Direct language without jargon'],
   ['Concise','Every sentence serves a decision'],
   ['Constructive','Offers a solution, not a complaint'],
   ['Timely','Issued when action is still possible'],
   ['Complete','Covers objectives, scope, findings and conclusion']]},
 {'type':'h','t':'3) Recommendations and action plans'},
 {'type':'ul','items':[
   'The recommendation addresses whoever holds the decision and the resources.',
   'It specifies actions, not general outcomes.',
   'Cost against benefit is estimated where relevant.',
   'Management’s action plan is attached: action, owner, date.',
   'An agreed alternative is documented, with risk acceptance where needed.']},
 {'type':'p','t':'A weak recommendation produces weak follow-up: “strengthen controls” cannot be measured, while “add electronic approval for purchase orders above SAR 50,000 before payment, owner: purchasing manager, date: 31 March” can be tracked and closed.'},
 {'type':'h','t':'4) From draft to distribution'},
 {'type':'table','title':'Stages',
  'head':['Stage','Purpose'],
  'rows':[
   ['Draft','Frame the findings and the conclusion'],
   ['Discussion with the process owner','Verify factual accuracy and context'],
   ['Management response','A documented action plan with owner and date'],
   ['Final issue','Approval, issue and defined distribution'],
   ['Correction','A corrected version when a material error is found']]},
 {'type':'p','t':'Errors and omissions after issue are not a disaster if handled: a correction is issued to everyone who received the original, with what changed and why documented. The real error is leaving it uncorrected once known.'},
]

en_s3 = [
 {'type':'p','t':'Questions come as finding wording or as a post-issue situation. The key: is the finding built on criteria and effect, is the recommendation actionable, and was the error handled with the right distribution?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['A finding written as “negligent payments”','Rewrite with criteria, condition, cause and measured effect'],
   ['Management disputes the facts','Discuss before issue to verify and correct what is proven wrong'],
   ['Management rejects a recommendation and accepts the risk','Document the acceptance and escalate to the authority'],
   ['A numerical error is found after issue','Correct it, distribute to all recipients and document'],
   ['A significant finding arises during the engagement','Report it immediately, orally then in writing, rather than waiting'],
   ['Management asks for a finding to be deleted','Refuse deletion; wording may change if a factual error is proven']]},
 {'type':'p','t':'On what is verified first in a report, the answer is factual accuracy. On who receives it, the answer is whoever can act and whoever must be informed under the charter and policy, not the whole organization.'},
]

en_s4 = [
 {'type':'p','t':'A function issued a draft report with 12 findings. Supervisory review found 4 with no written criteria, 3 with no measured effect, 5 recommendations with no named owner, and 2 with no date.'},
 {'type':'calc','title':'Measuring report completeness before issue',
  'lines':[
   ['Number of findings','12'],
   ['Findings without criteria','4 (33%)'],
   ['Findings without measured effect','3 (25%)'],
   ['Recommendations without an owner','5 (42%)'],
   ['Recommendations without a date','2 (17%)'],
   ['Findings with all four elements','12 − 4 − 3 = 5 findings (42%)'],
   ['Trackable recommendations','12 − 5 − 2 = 5 recommendations (42%)'],
   ['Decision','Return the draft: complete criteria and effect for every finding, and name an owner and date for every recommendation before issue']]},
 {'type':'note','t':'The problem is not the number of findings but their usability: a report with 12 untrackable findings is worse than one with 5 complete findings, because the first produces imaginary follow-up.'},
]

en_s5 = [
 {'type':'ul','items':[
   'A finding = criteria + condition + cause + effect.',
   'Root cause makes the recommendation possible.',
   'A report is accurate, objective, clear, concise, constructive, timely and complete.',
   'A recommendation is specific and addressed to whoever decides.',
   'An action plan has an action, an owner and a date.',
   'Facts are discussed before issue.',
   'Errors are corrected with distribution to every recipient.',
   'Distribution follows the charter and policy, not the widest audience.']},
 {'type':'note','t':'Common mistakes: adjectives instead of measured effect; general recommendations; issuing with no discussion; deleting a finding on request; and correcting an error without telling the original recipients.'},
]

en_s6 = [
 {'type':'p','t':'A report is a tool for change: a finding built on criteria, condition, cause and effect, a specific recommendation with an owner and a date, and a report that is accurate, objective and clear, issued on time after facts are verified. Errors are corrected and redistributed, never left or hidden.'},
 {'type':'ul','items':[
   'No criteria, no judgment.',
   'No effect, no ranking.',
   'No owner, no implementation.',
   'No discussion, no accuracy.',
   'No correction, no credibility.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What are the elements of a finding?','Criteria, condition, cause and effect'],
   ['What are the report attributes?','Accurate, objective, clear, concise, constructive, timely, complete'],
   ['What makes a recommendation acceptable?','Specific, actionable and addressed to whoever decides'],
   ['What must an action plan contain?','Action, owner and date'],
   ['When is the report discussed?','Before issue, to verify facts'],
   ['What happens after a post-issue error?','Correction, distribution to all recipients, documentation'],
   ['What if management refuses?','Document the refusal and risk acceptance and escalate to the authority']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Complete findings ratio','Findings with all four elements ÷ total findings'],
   ['Trackable recommendations ratio','Recommendations with owner and date ÷ total recommendations'],
   ['Measured effect','Value at risk × proportion of non-compliant cases'],
   ['Issue lag','Report date − fieldwork end date']]},
]

mcq_ar = [
 {'q':'ما العناصر الأربعة للنتيجة؟',
  'opts':['المقدمة والوصف والتوصية والخاتمة','المعيار والحالة والسبب والأثر','الاسم والتاريخ والرقم والتوقيع','الهدف والنطاق والمنهجية والنتيجة'],
  'a':1,
  'why':'النتيجة المهنية تُبنى على معيار (ما ينبغي) وحالة (ما هو) وسبب (لماذا) وأثر (الخطر).'},
 {'q':'لماذا يُكتب السبب الجذري لا العَرَض؟',
  'opts':['لإطالة التقرير','لأن التوصية تُبنى عليه وتصبح قابلة للتنفيذ','لأن الإدارة تفضله','لتقليل النتائج'],
  'a':1,
  'why':'«ضعف الالتزام» يُنتج توصية «التزم»؛ السبب الجذري يُنتج إجراءً محددًا قابلًا للقياس.'},
 {'q':'ما صفة التقرير التي تعني إصداره حين يمكن التصرف؟',
  'opts':['الموضوعية','الموقوت','الإيجاز','الاكتمال'],
  'a':1,
  'why':'التوقيت يعني أن التقرير يصل قبل فوات القدرة على المعالجة، وإلا فقد قيمته.'},
 {'q':'توصية «تعزيز الرقابة» فيها عيب أنها:',
  'opts':['طويلة','غير قابلة للقياس والمتابعة','مكلفة','غير مهذبة'],
  'a':1,
  'why':'التوصية العامة لا يمكن قياس تنفيذها؛ المطلوب إجراء محدد بمالك وموعد.'},
 {'q':'اكتُشف خطأ رقمي بعد إصدار التقرير. الإجراء؟',
  'opts':['تجاهله','تصحيح وتوزيع على كل من تلقى التقرير الأصلي وتوثيق التغيير','إصدار تقرير جديد بلا ذكر','إبلاغ الإدارة فقط'],
  'a':1,
  'why':'التصحيح يُوزّع على المستلمين أنفسهم ويُوثّق؛ إخفاء الخطأ يمس المصداقية.'},
 {'q':'الإدارة ترفض توصية وتقبل المخاطرة. القرار؟',
  'opts':['حذف التوصية','توثيق الرفض وقبول المخاطرة ورفعه للمستوى المخوّل','تنفيذ التوصية بالإكراه','إبلاغ الجهة التنظيمية فورًا'],
  'a':1,
  'why':'قبول المخاطرة قرار إداري يُوثّق ويُرفع للمستوى المخوّل (المجلس عند اللزوم)، ولا يُخفى.'},
 {'q':'متى تُناقش النتائج مع مالك العملية؟',
  'opts':['بعد الإصدار','قبل الإصدار للتحقق من دقة الوقائع','في اجتماع المجلس','لا تُناقش'],
  'a':1,
  'why':'المناقشة قبل الإصدار تصحح الوقائع وتتيح سياقًا قد يعدّل الصياغة دون المساس بالجوهر.'},
 {'q':'ما شرط التوزيع الصحيح للتقرير؟',
  'opts':['أوسع نطاق ممكن','وفق الميثاق والسياسة لمن يملك التصرف ويجب إبلاغه','لجميع الموظفين','للمراجع الخارجي فقط'],
  'a':1,
  'why':'التوزيع محدد بالميثاق والسياسة والسرية، لا بأوسع نطاق.'},
]

en_mcq = [
 {'q':'What are the four elements of a finding?',
  'opts':['Introduction, description, recommendation, closing','Criteria, condition, cause, effect','Name, date, number, signature','Objective, scope, method, conclusion'],
  'a':1,
  'why':'A professional finding rests on criteria (what should be), condition (what is), cause (why) and effect (risk).'},
 {'q':'Why is root cause written rather than symptom?',
  'opts':['To lengthen the report','Because the recommendation is built on it and becomes actionable','Because management prefers it','To reduce findings'],
  'a':1,
  'why':'“Weak compliance” yields “comply”; a root cause yields a specific, measurable action.'},
 {'q':'Which report attribute means issuing it while action is still possible?',
  'opts':['Objective','Timely','Concise','Complete'],
  'a':1,
  'why':'Timeliness means the report arrives before the ability to act is lost, otherwise its value is gone.'},
 {'q':'The recommendation “strengthen controls” is defective because it is:',
  'opts':['Too long','Not measurable or trackable','Too expensive','Impolite'],
  'a':1,
  'why':'A general recommendation cannot be measured; a specific action with an owner and a date is required.'},
 {'q':'A numerical error is found after the report is issued. The action?',
  'opts':['Ignore it','Correct it, distribute to all original recipients and document the change','Issue a new report without saying why','Tell management only'],
  'a':1,
  'why':'The correction goes to the same recipients and is documented; hiding it damages credibility.'},
 {'q':'Management rejects a recommendation and accepts the risk. The decision?',
  'opts':['Delete the recommendation','Document the rejection and risk acceptance and escalate to the authority','Force implementation','Notify the regulator immediately'],
  'a':1,
  'why':'Risk acceptance is a management decision that is documented and escalated to the right authority, not hidden.'},
 {'q':'When are findings discussed with the process owner?',
  'opts':['After issue','Before issue, to verify factual accuracy','At the board meeting','Never'],
  'a':1,
  'why':'Discussion before issue corrects facts and allows context that may change wording without changing substance.'},
 {'q':'What governs correct report distribution?',
  'opts':['The widest possible audience','The charter and policy: whoever can act and must be informed','All employees','The external auditor only'],
  'a':1,
  'why':'Distribution is bounded by the charter, policy and confidentiality, not by the widest audience.'},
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

d = {'slug':'c3-06','crumb_ar':'الجزء الثالث · القسم د · الموضوع ٦','crumb_en':'Part 3 · Section D · Topic 6',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-06.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
