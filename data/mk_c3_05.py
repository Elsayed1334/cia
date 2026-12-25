# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'برنامج تحسين الجودة والتقييم الخارجي'
ar['sub'] = ('الجزء الثالث · القسم ج — كيف تتأكد الوظيفة من مطابقتها للمعايير وجودة أدائها: التقييمات الداخلية '
             'المستمرة والدورية، والتقييم الخارجي كل خمس سنوات، ومؤشرات الأداء، والإفصاح عن عدم المطابقة، '
             'وخطة التحسين (المعايير 8.3 و8.4 و12.1–12.3).')

ar['tree'] = [
 {'t': 'برنامج الجودة', 'kids': [
   'تقييم داخلي مستمر (إشراف)',
   'تقييم داخلي دوري (ذاتي)',
   'تقييم خارجي كل ٥ سنوات',
   'خطة تحسين بمتابعة']},
 {'t': 'المطابقة', 'kids': [
   'مطابق / مطابق جزئيًا / غير مطابق',
   'أدلة المطابقة وتوثيقها',
   'أثر عدم المطابقة على المهام',
   'الإفصاح للمجلس']},
 {'t': 'الأداء', 'kids': [
   'مؤشرات التغطية والوقت والأثر',
   'رضا أصحاب المصلحة',
   'تنفيذ التوصيات',
   'تكلفة الساعة والقيمة']},
 {'t': 'التحسين', 'kids': [
   'السبب الجذري للفجوة',
   'إجراء تصحيحي بمالك وموعد',
   'تدريب وأدوات ومنهجية',
   'قياس الأثر بعد الإجراء']},
]

s1 = [
 {'type':'p','t':'برنامج تحسين الجودة ليس تقريرًا سنويًا عن «حالتنا جيدة»، بل نظام مستمر يجيب على سؤالين: هل نلتزم المعايير فعليًا؟ وهل نُحسّن أداءنا؟ الأول يُقاس بالتقييمات (داخلية مستمرة ودورية، وخارجية كل خمس سنوات)، والثاني بمؤشرات أداء وإجراءات تصحيح تُغلق.'},
 {'type':'p','t':'القيمة الحقيقية في الإفصاح لا في التقييم: وظيفة تجد فجوة وتصلحها أفضل من وظيفة لا تجد شيئًا. ولهذا تُوثّق نتائج التقييم وتُبلَّغ للمجلس، وتُتابع الإجراءات حتى الإغلاق. أما التقييم الخارجي فهو تحقق مستقل من أن البرنامج الداخلي نفسه يعمل.'},
 {'type':'note','t':'قاعدة: الجودة تُبنى بالمنهجية، وتُقاس بالتقييم والمؤشرات، وتُثبت بالإفصاح والمتابعة. والتقييم الخارجي كل خمس سنوات على الأقل.'},
]

s2 = [
 {'type':'h','t':'١) مكوّنات البرنامج'},
 {'type':'table','title':'أدوات التقييم',
  'head':['الأداة','التكرار','الغرض'],
  'rows':[
   ['إشراف ومراجعة أثناء المهام','مستمر','منع الخطأ قبل التقرير'],
   ['تقييم ذاتي دوري','سنوي أو نصف سنوي','قياس المطابقة والأداء'],
   ['ملاحظات أصحاب المصلحة','دوري','قياس الأثر والعلاقة'],
   ['تقييم خارجي مستقل','كل ٥ سنوات على الأقل','تحقق مستقل من المطابقة'],
   ['مؤشرات أداء','شهري/ربعي','توجيه التحسين']]},
 {'type':'h','t':'٢) المطابقة وكيف تُقاس'},
 {'type':'p','t':'لكل متطلب في المعايير حالة: مطابق، أو مطابق جزئيًا، أو غير مطابق. والحكم يحتاج دليلًا: سياسة مكتوبة، أو ورقة عمل، أو محضر، أو تقرير. التقييم الذي يكتب «مطابق» بلا دليل هو تقييم شكلي.'},
 {'type':'table','title':'حالة المطابقة والأثر',
  'head':['الحالة','المعنى','الإجراء'],
  'rows':[
   ['مطابق','المتطلب منفّذ وموثق','استمرار ومراقبة'],
   ['مطابق جزئيًا','منفّذ بفجوة محدودة','إجراء تصحيحي بموعد'],
   ['غير مطابق','غير منفّذ أو بفجوة جوهرية','إجراء عاجل وإفصاح للمجلس']]},
 {'type':'h','t':'٣) التقييم الخارجي'},
 {'type':'ul','items':[
   'يُجرى كل خمس سنوات على الأقل، وقد يُطلب أكثر عند تغيّر جوهري.',
   'يُؤدّيه مقيّم مؤهل مستقل عن المنشأة والوظيفة.',
   'يشمل المطابقة للمعايير وجودة الأداء معًا.',
   'نتائجه تُبلَّغ للمجلس والإدارة العليا مع خطة تحسين.',
   'اختيار المقيّم يخضع لفحص الاستقلالية وتعارض المصالح.']},
 {'type':'p','t':'الاستقلالية هنا ليست شكلية: مقيّم يعتمد على الوظيفة في أعمال مستقبلية، أو يقدّم لها خدمات استشارية في الوقت نفسه، يُضعف قيمة التقييم. ويُوثّق أساس اختياره ونتيجته.'},
 {'type':'h','t':'٤) مؤشرات الأداء'},
 {'type':'table','title':'مؤشرات شائعة',
  'head':['المؤشر','ما يقيسه'],
  'rows':[
   ['نسبة إنجاز الخطة','الالتزام بالتغطية المخططة'],
   ['زمن دورة المهمة','الكفاءة من التخطيط للتقرير'],
   ['نسبة تنفيذ التوصيات','الأثر الفعلي لا عدد التوصيات'],
   ['نسبة تغطية المخاطر العالية','جودة التوجيه'],
   ['رضا أصحاب المصلحة','القيمة المدركة والعلاقة'],
   ['نسبة اجتياز مراجعة الجودة','جودة التوثيق والاستنتاج'],
   ['ساعات التدريب والشهادات','بناء القدرات']]},
 {'type':'p','t':'المؤشرات تُقرأ معًا لا فرادى: نسبة تنفيذ توصيات ٩٥٪ مع تغطية مخاطر عالية ٤٠٪ تعني أن الوظيفة مشغولة بتفاصيل صغيرة، لا بأنها ناجحة. والمؤشر الذي لا يؤدي إلى قرار أو إجراء هو زينة تقارير.'},
]

s3 = [
 {'type':'p','t':'الأسئلة تُعطى كموقف جودة: فجوة اكتُشفت، أو نتيجة تقييم خارجي، أو مؤشر متراجع. المفتاح: هل الفجوة جوهرية؟ هل تُبلَّغ للمجلس؟ هل هناك إجراء بمالك وموعد ومتابعة؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['فجوة في التوثيق اكتُشف بعضها في مهمة','إجراء تصحيحي وتدريب ومتابعة، وإبلاغ إن كانت جوهرية'],
   ['تقييم خارجي: مطابقة جزئية في إدارة الموارد','خطة تحسين بمالك وموعد تُعرض على المجلس'],
   ['مؤشر زمن الدورة يتراجع ٣ أرباع','تحليل سبب جذري وإجراء على المنهجية والموارد'],
   ['مقيّم خارجي قدّم استشارات للوظيفة','تعارض مصالح: يُختار مقيّم آخر'],
   ['فجوة جوهرية أثّرت على مهمة منشورة','إفصاح للمجلس وتقييم أثر على المهمة والقرار'],
   ['رضا أصحاب المصلحة منخفض مع جودة عالية','مراجعة أسلوب التواصل والتوقعات لا التنازل عن الاستقلالية']]},
 {'type':'p','t':'في أسئلة «كل كم يُجرى التقييم الخارجي؟» الجواب: كل خمس سنوات على الأقل. وفي «من يتلقى نتيجة التقييم؟» الجواب: المجلس والإدارة العليا. وفي «ما شرط المقيّم؟» الجواب: مؤهل ومستقل.'},
]

s4 = [
 {'type':'p','t':'وظيفة أنهت تقييمها الذاتي السنوي. النتائج: إنجاز الخطة ٩٢٪، زمن الدورة ٤٢ يومًا مقابل هدف ٣٥، تنفيذ التوصيات ٧٨٪ مقابل ٨٥، رضا أصحاب المصلحة ٤٫١ من ٥ مقابل ٤٫٠، تغطية المخاطر العالية ٨٨٪ مقابل ٩٠، ساعات التدريب ٣٢ مقابل ٤٠.'},
 {'type':'calc','title':'لوحة المؤشرات وقرار التحسين',
  'lines':[
   ['إنجاز الخطة','٩٢٪ (الهدف ٩٠) — محقق'],
   ['زمن الدورة','٤٢ يومًا (الهدف ٣٥) — غير محقق'],
   ['تنفيذ التوصيات','٧٨٪ (الهدف ٨٥) — غير محقق'],
   ['رضا أصحاب المصلحة','٤٫١ (الهدف ٤٫٠) — محقق'],
   ['تغطية المخاطر العالية','٨٨٪ (الهدف ٩٠) — غير محقق'],
   ['ساعات التدريب','٣٢ (الهدف ٤٠) — غير محقق'],
   ['المؤشرات المحققة','٢ من ٦ = ٣٣٪'],
   ['السبب الجذري المشترك','نقص الساعات المتاحة وضغط المهام على حساب التدريب والتوثيق'],
   ['القرار','خطة تحسين: إعادة توزيع الساعات، تدريب ٨ ساعات إضافية لكل مراجع، ومراجعة إشرافية أسبوعية']]},
 {'type':'note','t':'المؤشرات المتراجعة تشير إلى سبب واحد غالبًا. هنا الضغط على الساعات يفسّر زمن الدورة والتدريب والتوصيات معًا؛ ومعالجة كل مؤشر منفصلًا كانت ستضيع الوقت.'},
]

s5 = [
 {'type':'ul','items':[
   'البرنامج يشمل تقييمًا داخليًا مستمرًا ودوريًا وخارجيًا.',
   'التقييم الخارجي كل ٥ سنوات على الأقل بمقيّم مستقل مؤهل.',
   'لكل حكم مطابقة دليل موثق.',
   'الفجوة الجوهرية تُفصح للمجلس.',
   'المؤشرات تُقرأ معًا لا فرادى.',
   'لكل إجراء تصحيحي مالك وموعد ومتابعة.',
   'المقيّم الخارجي لا يقدّم خدمات استشارية في الوقت نفسه.',
   'نتائج التقييم تُبلَّغ للمجلس والإدارة العليا.']},
 {'type':'note','t':'أخطاء شائعة: تقييم شكلي بلا أدلة؛ الاكتفاء بالتقييم الداخلي؛ إخفاء فجوة جوهرية؛ مؤشرات لا تُغيّر قرارًا؛ وإجراءات تصحيحية بلا مالك ولا موعد.'},
]

s6 = [
 {'type':'p','t':'برنامج الجودة يجعل المطابقة والأداء قابلين للقياس: تقييم داخلي مستمر ودوري، وتقييم خارجي مستقل كل خمس سنوات، ومؤشرات تُقرأ معًا، وإفصاح عن الفجوات، وخطة تحسين بمالك وموعد. قيمته في التحسين لا في التقرير، وفي الإفصاح لا في التجميل.'},
 {'type':'ul','items':[
   'الجودة تُبنى بالمنهجية وتُقاس بالتقييم.',
   'المطابقة تحتاج دليلًا.',
   'الخارجي تحقق مستقل من البرنامج نفسه.',
   'المؤشرات توجه القرار.',
   'الإفصاح والمتابعة يُغلقان الحلقة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما مكوّنات البرنامج؟','تقييم مستمر ودوري داخلي، خارجي كل ٥ سنوات، مؤشرات، إجراءات تحسين'],
   ['ما شرط المقيّم الخارجي؟','مؤهل ومستقل بلا تعارض مصالح'],
   ['متى يُفصح للمجلس؟','عند فجوة جوهرية أو عدم مطابقة مؤثرة'],
   ['كيف تُقرأ المؤشرات؟','معًا، مع سبب جذري مشترك'],
   ['ما شرط الإجراء التصحيحي؟','مالك وموعد ودليل إغلاق'],
   ['من يتلقى النتائج؟','المجلس والإدارة العليا']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['نسبة المؤشرات المحققة','المؤشرات المحققة ÷ إجمالي المؤشرات'],
   ['نسبة المطابقة','المتطلبات المطابقة ÷ إجمالي المتطلبات'],
   ['زمن الدورة','تاريخ التقرير − تاريخ بدء التخطيط'],
   ['نسبة تنفيذ التوصيات','التوصيات المنفذة ÷ التوصيات المستحقة']]},
]

en = {}
en['title'] = 'The quality assurance and improvement programme'
en['sub'] = ('Part 3 · Section C — how the function confirms its conformance and performance: ongoing and periodic '
             'internal assessments, an external assessment at least every five years, performance measures, '
             'disclosure of non-conformance and the improvement plan (Standards 8.3, 8.4 and 12.1–12.3).')

en['tree'] = [
 {'t': 'The programme', 'kids': [
   'Ongoing internal assessment (supervision)',
   'Periodic internal self-assessment',
   'External assessment every 5 years',
   'An improvement plan with follow-up']},
 {'t': 'Conformance', 'kids': [
   'Conforms / partially conforms / does not conform',
   'Evidence behind the judgment',
   'Effect of non-conformance on engagements',
   'Disclosure to the board']},
 {'t': 'Performance', 'kids': [
   'Coverage, cycle time and impact measures',
   'Stakeholder satisfaction',
   'Implementation of recommendations',
   'Cost per hour and value']},
 {'t': 'Improvement', 'kids': [
   'Root cause of the gap',
   'A corrective action with owner and date',
   'Training, tools and methodology',
   'Measuring the effect afterwards']},
]

en_s1 = [
 {'type':'p','t':'A quality programme is not an annual report saying “we are fine”. It is a continuing system answering two questions: do we actually conform to the Standards, and are we improving our performance? The first is measured by assessments (ongoing and periodic internally, external every five years), the second by performance measures and corrective actions that get closed.'},
 {'type':'p','t':'The real value is in disclosure, not in the assessment: a function that finds a gap and fixes it is better than one that finds nothing. Assessment results are documented, reported to the board, and actions are tracked to closure. The external assessment is an independent check that the internal programme itself works.'},
 {'type':'note','t':'Rule: quality is built by methodology, measured by assessment and indicators, and proven by disclosure and follow-up. The external assessment happens at least every five years.'},
]

en_s2 = [
 {'type':'h','t':'1) Programme components'},
 {'type':'table','title':'Assessment tools',
  'head':['Tool','Frequency','Purpose'],
  'rows':[
   ['Supervision and review during engagements','Continuous','Prevent error before the report'],
   ['Periodic self-assessment','Annual or half-yearly','Measure conformance and performance'],
   ['Stakeholder feedback','Periodic','Measure impact and the relationship'],
   ['Independent external assessment','At least every 5 years','Independent verification of conformance'],
   ['Performance measures','Monthly or quarterly','Steer improvement']]},
 {'type':'h','t':'2) Conformance and how it is judged'},
 {'type':'p','t':'Every requirement in the Standards carries a status: conforms, partially conforms, or does not conform. The judgment needs evidence: a written policy, a workpaper, minutes or a report. An assessment that writes “conforms” with no evidence is a formality.'},
 {'type':'table','title':'Status and effect',
  'head':['Status','Meaning','Action'],
  'rows':[
   ['Conforms','Requirement implemented and documented','Continue and monitor'],
   ['Partially conforms','Implemented with a limited gap','Corrective action with a date'],
   ['Does not conform','Not implemented or a material gap','Urgent action and board disclosure']]},
 {'type':'h','t':'3) The external assessment'},
 {'type':'ul','items':[
   'Performed at least every five years, and sooner after a material change.',
   'Delivered by a qualified assessor independent of the organization and the function.',
   'Covers both conformance with the Standards and performance quality.',
   'Results go to the board and senior management with an improvement plan.',
   'Selecting the assessor requires a check on independence and conflicts.']},
 {'type':'p','t':'Independence here is not cosmetic: an assessor who depends on the function for future work, or who provides it advisory services at the same time, weakens the assessment. The basis for selection and the outcome are documented.'},
 {'type':'h','t':'4) Performance measures'},
 {'type':'table','title':'Common measures',
  'head':['Measure','What it reflects'],
  'rows':[
   ['Plan completion','Adherence to planned coverage'],
   ['Engagement cycle time','Efficiency from planning to report'],
   ['Recommendation implementation rate','Real impact, not the number of recommendations'],
   ['High-risk coverage','Quality of targeting'],
   ['Stakeholder satisfaction','Perceived value and the relationship'],
   ['Quality review pass rate','Documentation and conclusion quality'],
   ['Training hours and certifications','Capability building']]},
 {'type':'p','t':'Measures are read together, not individually: a 95% implementation rate with 40% high-risk coverage means the function is busy with small detail, not that it is succeeding. A measure that leads to no decision or action is report decoration.'},
]

en_s3 = [
 {'type':'p','t':'Questions arrive as a quality situation: a gap found, an external assessment result, a declining indicator. The key: is the gap material, is it disclosed to the board, and is there an action with an owner, a date and follow-up?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['Documentation gaps found during an engagement','Corrective action, training and follow-up; disclose if material'],
   ['External assessment: partial conformance on resource management','An improvement plan with owner and date, presented to the board'],
   ['Cycle time worsening for three quarters','Root cause analysis and action on methodology and resources'],
   ['The assessor previously advised the function','A conflict of interest: choose another assessor'],
   ['A material gap affected an issued engagement','Disclose to the board and assess the effect on the engagement and decisions'],
   ['Low stakeholder satisfaction despite high quality','Review communication and expectations, not independence']]},
 {'type':'p','t':'On how often the external assessment happens, the answer is at least every five years. On who receives the results, the board and senior management. On the assessor’s condition, qualified and independent.'},
]

en_s4 = [
 {'type':'p','t':'A function completed its annual self-assessment. Results: plan completion 92%, cycle time 42 days against a 35-day target, recommendation implementation 78% against 85%, stakeholder satisfaction 4.1 of 5 against 4.0, high-risk coverage 88% against 90%, training hours 32 against 40.'},
 {'type':'calc','title':'The scorecard and the improvement decision',
  'lines':[
   ['Plan completion','92% (target 90) — met'],
   ['Cycle time','42 days (target 35) — not met'],
   ['Recommendation implementation','78% (target 85) — not met'],
   ['Stakeholder satisfaction','4.1 (target 4.0) — met'],
   ['High-risk coverage','88% (target 90) — not met'],
   ['Training hours','32 (target 40) — not met'],
   ['Measures met','2 of 6 = 33%'],
   ['Common root cause','Shortage of available hours, with engagements crowding out training and documentation'],
   ['Decision','Improvement plan: redistribute hours, add 8 training hours per auditor, and hold weekly supervisory review']]},
 {'type':'note','t':'Declining measures usually share one cause. Here hour pressure explains cycle time, training and implementation together; treating each measure separately would have wasted effort.'},
]

en_s5 = [
 {'type':'ul','items':[
   'The programme includes ongoing, periodic and external assessment.',
   'The external assessment is at least every five years by a qualified independent assessor.',
   'Every conformance judgment needs documented evidence.',
   'A material gap is disclosed to the board.',
   'Measures are read together, not individually.',
   'Every corrective action has an owner, a date and follow-up.',
   'The external assessor provides no advisory services at the same time.',
   'Results go to the board and senior management.']},
 {'type':'note','t':'Common mistakes: a formal assessment with no evidence; relying on internal assessment alone; hiding a material gap; measures that change no decision; and corrective actions with no owner or date.'},
]

en_s6 = [
 {'type':'p','t':'A quality programme makes conformance and performance measurable: ongoing and periodic internal assessment, an independent external assessment every five years, measures read together, disclosure of gaps, and an improvement plan with owners and dates. Its value is in improvement, not the report, and in disclosure, not presentation.'},
 {'type':'ul','items':[
   'Quality is built by methodology and measured by assessment.',
   'Conformance needs evidence.',
   'The external assessment checks the programme itself.',
   'Measures steer decisions.',
   'Disclosure and follow-up close the loop.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What are the programme components?','Ongoing and periodic internal assessment, external every 5 years, measures, improvement actions'],
   ['What is required of the external assessor?','Qualified and independent, with no conflict of interest'],
   ['When is the board told?','On a material gap or significant non-conformance'],
   ['How are measures read?','Together, with a shared root cause'],
   ['What must a corrective action have?','An owner, a date and evidence of closure'],
   ['Who receives the results?','The board and senior management']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Measures met','Measures met ÷ total measures'],
   ['Conformance rate','Conforming requirements ÷ total requirements'],
   ['Cycle time','Report date − planning start date'],
   ['Implementation rate','Recommendations implemented ÷ recommendations due']]},
]

mcq_ar = [
 {'q':'كل كم يُجرى التقييم الخارجي للجودة؟',
  'opts':['كل سنة','كل ٥ سنوات على الأقل','كل ١٠ سنوات','عند الطلب فقط'],
  'a':1,
  'why':'المعايير تطلب تقييمًا خارجيًا كل خمس سنوات على الأقل، وبأسرع عند تغيّر جوهري.'},
 {'q':'ما شرط المقيّم الخارجي؟',
  'opts':['أن يكون من الإدارة العليا','مؤهل ومستقل بلا تعارض مصالح','أن يكون من نفس القطاع فقط','أن يعتمده المدير المالي'],
  'a':1,
  'why':'الاستقلال والكفاءة شرطان؛ مقيّم يعتمد على الوظيفة أو يقدّم لها استشارات يفقد قيمته.'},
 {'q':'ماذا يعني «مطابق جزئيًا»؟',
  'opts':['غير منفّذ','منفّذ بفجوة محدودة تحتاج إجراء تصحيحي','منفّذ بالكامل','لا يحتاج دليلًا'],
  'a':1,
  'why':'المطابقة الجزئية تنفيذ بفجوة محدودة، وتُعالج بإجراء تصحيحي بموعد، بخلاف الفجوة الجوهرية.'},
 {'q':'فجوة جوهرية اكتُشفت في تقييم داخلي. الإجراء؟',
  'opts':['إصلاحها بهدوء','إفصاح للمجلس وخطة تصحيح','تأجيلها للسنة القادمة','تجاهلها'],
  'a':1,
  'why':'الفجوة الجوهرية تُفصح للمجلس مع خطة تصحيح؛ الإخفاء يمس المصداقية والحوكمة.'},
 {'q':'نسبة تنفيذ توصيات ٩٥٪ مع تغطية مخاطر عالية ٤٠٪ تعني:',
  'opts':['أداء ممتاز','انشغالًا بتفاصيل صغيرة وضعفًا في التوجيه المخاطري','خطأ في القياس','زيادة الموارد'],
  'a':1,
  'why':'المؤشرات تُقرأ معًا؛ ارتفاع التنفيذ مع انخفاض التغطية يشير إلى سوء توجيه لا نجاح.'},
 {'q':'ما الذي يجعل الإجراء التصحيحي قابلًا للإغلاق؟',
  'opts':['نية التحسين','مالك وموعد ودليل إغلاق','إبلاغ الإدارة','تقرير طويل'],
  'a':1,
  'why':'بلا مالك وموعد ودليل إغلاق يبقى الإجراء وعدًا لا يُقاس.'},
 {'q':'من يتلقى نتائج التقييم الخارجي؟',
  'opts':['مالكو العمليات','المجلس والإدارة العليا','المراجع الخارجي فقط','الموارد البشرية'],
  'a':1,
  'why':'النتائج تُبلَّغ للمجلس والإدارة العليا لأنها تخص الحوكمة والموارد والجودة.'},
 {'q':'لماذا لا يكفي التقييم الذاتي وحده؟',
  'opts':['لأنه مكلف','لأنه يفتقر إلى التحقق المستقل من البرنامج نفسه','لأنه سريع','لأنه يحتاج موافقة الإدارة'],
  'a':1,
  'why':'التقييم الذاتي مفيد لكنه ليس مستقلًا؛ الخارجي يتحقق من أن البرنامج يعمل بموضوعية.'},
]

en_mcq = [
 {'q':'How often is the external quality assessment performed?',
  'opts':['Every year','At least every five years','Every ten years','Only on request'],
  'a':1,
  'why':'The Standards require an external assessment at least every five years, and sooner after a material change.'},
 {'q':'What is required of the external assessor?',
  'opts':['To come from senior management','To be qualified and independent, with no conflict of interest','To be from the same industry only','To be approved by the CFO'],
  'a':1,
  'why':'Independence and competence are both required; an assessor who depends on the function or advises it loses value.'},
 {'q':'What does “partially conforms” mean?',
  'opts':['Not implemented','Implemented with a limited gap needing corrective action','Fully implemented','Needs no evidence'],
  'a':1,
  'why':'Partial conformance is implementation with a limited gap, handled by a dated corrective action, unlike a material gap.'},
 {'q':'A material gap is found in an internal assessment. The action?',
  'opts':['Fix it quietly','Disclose to the board with a corrective plan','Defer to next year','Ignore it'],
  'a':1,
  'why':'A material gap is disclosed to the board with a corrective plan; concealment damages credibility and governance.'},
 {'q':'A 95% recommendation implementation rate with 40% high-risk coverage means:',
  'opts':['Excellent performance','Busy with small detail and weak risk targeting','A measurement error','A need for more resources'],
  'a':1,
  'why':'Measures are read together; high implementation with low coverage signals poor targeting, not success.'},
 {'q':'What makes a corrective action closable?',
  'opts':['An intention to improve','An owner, a date and evidence of closure','Informing management','A long report'],
  'a':1,
  'why':'Without an owner, a date and closure evidence, the action stays an unmeasured promise.'},
 {'q':'Who receives external assessment results?',
  'opts':['Process owners','The board and senior management','The external auditor only','Human resources'],
  'a':1,
  'why':'Results concern governance, resources and quality, so they go to the board and senior management.'},
 {'q':'Why is self-assessment alone insufficient?',
  'opts':['It is expensive','It lacks independent verification of the programme itself','It is fast','It needs management approval'],
  'a':1,
  'why':'Self-assessment is useful but not independent; the external assessment verifies the programme works objectively.'},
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

d = {'slug':'c3-05','crumb_ar':'الجزء الثالث · القسم ج · الموضوع ٥','crumb_en':'Part 3 · Section C · Topic 5',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-05.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
