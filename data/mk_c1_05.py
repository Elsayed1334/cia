# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الكفاءة والعناية المهنية الواجبة والسرية'
ar['sub'] = ('الجزء الأول · القسم ب (الأخلاقيات والمهنية) — المعارف والمهارات المطلوبة وكيف تُطوَّر أو تُستقدم، '
             'العناية المهنية الواجبة ومقارنة التكلفة بالمنفعة، الشك المهني، والسرية وحماية المعلومات '
             '(المعايير 3.1 و3.2 و4.1 و4.2 و4.3 و5.1 و5.2).')

ar['tree'] = [
 {'t': 'الكفاءة (3.1) والتطوير (3.2)', 'kids': [
   'معارف ومهارات وخبرات لازمة للوفاء بالمسؤوليات',
   'مهارات: تواصل، تفكير ناقد، بحث، تفاوض، بناء علاقات، إدارة تغيير',
   'فضول مهني وتعلّم مستمر',
   'التطوير المهني المستمر (CPD)']},
 {'t': 'العناية المهنية الواجبة (4.2)', 'kids': [
   'تقييم الاستراتيجية والأهداف',
   'تقييم كفاية وفعالية الحوكمة والمخاطر والرقابة',
   'مقارنة التكلفة بالمنفعة المحتملة',
   'احتمال الأخطاء والغش وعدم الامتثال']},
 {'t': 'الشك المهني (4.3)', 'kids': [
   'عقل غير متحيّز',
   'تقييم نقدي لموثوقية المعلومات',
   'التحقق لا التصديق',
   'التوازن: شك بلا اتهام']},
 {'t': 'السرية (5.1 و5.2)', 'kids': [
   'استخدام المعلومات للأغراض المشروعة فقط',
   'احترام الملكية والخصوصية',
   'حماية المعلومات وأدواتها',
   'الالتزام بالقوانين والسياسات']},
 {'t': 'التوافق مع المعايير (4.1)', 'kids': [
   'الالتزام بالمعايير في كل مهمة',
   'الإفصاح عن أي عدم توافق وأثره',
   'التوثيق كدليل على العناية']},
]

s1 = [
 {'type':'p','t':'ثلاثة مطالب مهنية تسير معًا: أن تكون كفؤًا، وأن تعمل بعناية واجبة، وأن تحفظ السر. الكفاءة بلا عناية تنتج عملًا سريعًا سطحيًا؛ والعناية بلا كفاءة تنتج جهدًا في الاتجاه الخطأ؛ والاثنان بلا سرية يفقدان ثقة المنشأة ويحوّلان المراجع إلى مصدر خطر.'},
 {'type':'p','t':'العناية المهنية الواجبة ليست «أقصى جهد ممكن»، بل الجهد الذي يوازن بين التكلفة والمنفعة واحتمال الخطأ وأهمية الموضوع. المراجع لا يفحص كل معاملة، بل يفحص ما يكفي لتكوين استنتاج مدعوم، ويوثّق لماذا كان ذلك كافيًا.'},
 {'type':'note','t':'قاعدة: العناية الواجبة تُقاس بما يفعله «مراجع حكيم في نفس الظروف»، لا بالنتيجة. مهمة انتهت باستنتاج خاطئ لا تعني بالضرورة إهمالًا، ومهمة انتهت باستنتاج صحيح قد تكون أهملت العناية.'},
]

s2 = [
 {'type':'h','t':'١) الكفاءة: المعارف والمهارات (المعيار 3.1)'},
 {'type':'p','t':'المعيار يطلب أن تمتلك الوظيفة — أو تستقدم — المعارف والمهارات والخبرات اللازمة. المهارات المطلوبة ليست محاسبية فقط: تواصل شفهي وكتابي، تفكير ناقد وحل مشكلات، بحث وجمع معلومات، إقناع وتفاوض وإدارة خلافات، بناء علاقات وثقة، إدارة تغيير، وفضول مهني. أسئلة الامتحان تعرض موقفًا (مثل فريق لا يستطيع قراءة عقد تقني) وتسأل عن الإجراء: تدريب، أو استقدام خبير، أو إشراف خارجي — لا «المحاولة بأقل جهد».'},
 {'type':'p','t':'التطوير المهني المستمر (3.2) واجب لا اختيار. عمليًا: خطة تطوير سنوية، ساعات تدريب، شهادات، ومشاركة معرفية داخل الفريق. المؤشر العملي أن تُقارن احتياجات الخطة القادمة بكفاءات الفريق الحالية، وتُغطى الفجوة بتدريب أو استقدام.'},
 {'type':'h','t':'٢) العناية المهنية الواجبة (المعيار 4.2)'},
 {'type':'ul','items':[
   'فهم استراتيجية المنشأة وأهدافها، لأن المخاطر تُقاس بما يهدد الأهداف.',
   'تقييم كفاية وفعالية الحوكمة وإدارة المخاطر والرقابة، لا مجرد وجود وثائق.',
   'مقارنة تكلفة المهمة بالمنفعة المحتملة: ساعات الفريق مقابل قيمة النتيجة.',
   'تقدير احتمال الأخطاء والغش وعدم الامتثال وأثرها.',
   'الاحتفاظ بدليل يوضح أن الحكم المهني كان مبنيًا على معلومات كافية.']},
 {'type':'h','t':'٣) الشك المهني (المعيار 4.3)'},
 {'type':'p','t':'الشك المهني عقل غير متحيّز يقيّم الموثوقية تقييمًا نقديًا. عمليًا: لا تقبل تفسيرًا بلا دليل، وتتحقق من مصدر الأرقام، وتطلب الدليل الأصلي لا الملخص. لكن الشك ليس اتهامًا: المراجع الذي يبدأ بافتراض أن الجميع يكذب يستهلك موارده في المكان الخطأ ويفقد تعاون الإدارة.'},
 {'type':'h','t':'٤) السرية وحماية المعلومات (المعايير 5.1 و5.2)'},
 {'type':'table','title':'ما تقتضيه السرية عمليًا',
  'head':['المبدأ','التطبيق','الخطأ الشائع'],
  'rows':[
   ['استخدام المعلومات للغرض المشروع','لا استخدام بيانات المهمة لأي غرض آخر','استخدام قائمة موردين لفرصة عمل'],
   ['احترام الملكية','المعلومات ملك المنشأة لا ملك المراجع','حفظ نسخة دائمة على جهاز شخصي'],
   ['الخصوصية','حماية بيانات الأفراد والعملاء','إرسال ملف بيانات عملاء بلا تشفير'],
   ['الحماية','صلاحيات، تشفير، نسخ احتياطي، إتلاف آمن','مشاركة مجلد أوراق العمل مع كل الفريق'],
   ['الالتزام','قوانين حماية البيانات وسياسات المنشأة','إهمال متطلبات الإبلاغ عن حادث تسريب']]},
 {'type':'p','t':'السرية تبقى بعد انتهاء العمل وبعد ترك الوظيفة. وهي لا تمنع الإبلاغ عن مخالفة قانونية للمستوى المخوّل، لأن الإبلاغ النظامي مسار مشروع لا إفشاء.'},
]

s3 = [
 {'type':'p','t':'أسئلة العناية الواجبة تعرض موقفًا فيه ضغط على الوقت أو الموارد، والمطلوب اختيار تصرف. القاعدة: لا تُخفَّض العناية بصمت؛ إما تُوسَّع الموارد، أو يُضيّق النطاق رسميًا ويُوثَّق ويُبلَّغ. النطاق الضيق المعلن أفضل من نطاق واسع مزيّف.'},
 {'type':'table','title':'مؤشرات العناية الواجبة مقابل إهمالها',
  'head':['علامة عناية','علامة إهمال'],
  'rows':[
   ['برنامج عمل مكتوب مربوط بأهداف المهمة','عمل مفتوح بلا برنامج'],
   ['توثيق الحكم المهني وقرارات النطاق','قرارات شفهية غير موثقة'],
   ['مراجعة عمل الفريق من مشرف','لا مراجعة قبل إصدار التقرير'],
   ['استخدام خبير عند نقص الكفاءة','تنفيذ عمل تقني بلا خبرة'],
   ['تقييم التكلفة مقابل المنفعة قبل التوسع','توسيع النطاق بلا مبرر'],
   ['حماية بيانات المهمة وتشفيرها','ملفات مفتوحة على أجهزة مشتركة']]},
 {'type':'p','t':'في أسئلة الشك المهني، الجواب الصحيح عادةً هو «احصل على دليل إضافي من مصدر مستقل»، لا «اقبل التفسير» ولا «أبلغ عن غش». التصعيد يأتي بعد فشل الحصول على دليل مقنع.'},
]

s4 = [
 {'type':'p','t':'مراجعة داخلية من ثلاثة مراجعين، خطة المهمة ٣٢٠ ساعة، وميزانية المهمة ١١٠ آلاف ريال (بمتوسط ٣٤٠ ريالًا للساعة). مدير المهمة اقترح تقليص الاختبار إلى ٢٤٠ ساعة لتوفير الوقت، وأحد المراجعين غير مؤهل لقراءة عقود تقنية المعلومات، وملف أوراق العمل مشترك على قرص شبكي مفتوح للفريق كله.'},
 {'type':'table','title':'الموقف والتحليل والقرار',
  'head':['الموقف','التحليل','القرار'],
  'rows':[
   ['تقليص الاختبار من ٣٢٠ إلى ٢٤٠ ساعة','تقليص صامت للعناية دون قرار موثق','توثيق النطاق المخفض وأثره وإبلاغ صاحب القرار'],
   ['مراجع غير مؤهل للعقود التقنية','فجوة كفاءة (3.1)','استقدام خبير أو تدريب قبل المهمة'],
   ['ملف أوراق عمل مفتوح للجميع','خطر سرية (5.2)','صلاحيات محدودة وتشفير وسجل وصول']]},
 {'type':'calc','title':'تكلفة العناية مقابل منفعتها',
  'lines':[
   ['الخطة الأصلية: ٣٢٠ ساعة × ٣٤٠ ريالًا','١٠٨٬٨٠٠ ريال'],
   ['الخطة المخفضة: ٢٤٠ ساعة × ٣٤٠ ريالًا','٨١٬٦٠٠ ريال'],
   ['التوفير المباشر','٢٧٬٢٠٠ ريال'],
   ['قيمة التعرض المحتمل في المخاطرة غير المغطاة','١٬٥٠٠٬٠٠٠ ريال'],
   ['احتمال حدوث الخطأ المقدّر','١٠٪'],
   ['الخسارة المتوقعة غير المغطاة','١٥٠٬٠٠٠ ريال'],
   ['القرار الاقتصادي','لا توفير: الخسارة المتوقعة ٥٫٥ أضعاف التوفير']]},
 {'type':'p','t':'الصياغة: «تقليص ٨٠ ساعة يوفر ٢٧ ألف ريال، ويترك مخاطرة بقيمة متوقعة ١٥٠ ألف ريال. نقترح الإبقاء على ٣٢٠ ساعة، أو تقليص النطاق رسميًا مع إبلاغ لجنة المراجعة بالأثر».'},
 {'type':'note','t':'العناية الواجبة ليست شعارًا: هي قرار تكلفة ومنفعة موثّق. وهذا هو شكل السؤال في الامتحان: رقم توفير مقابل رقم تعرض.'},
]

s5 = [
 {'type':'ul','items':[
   '3.1 الكفاءة: معارف ومهارات تُطوَّر أو تُستقدم، وليست محاسبية فقط.',
   '3.2 التطوير المستمر: خطة سنوية وفجوات مغطاة.',
   '4.1 التوافق: الالتزام بالمعايير والإفصاح عن أي عدم توافق.',
   '4.2 العناية: استراتيجية، حوكمة ومخاطر ورقابة، تكلفة مقابل منفعة، احتمال خطأ وغش.',
   '4.3 الشك المهني: عقل غير متحيّز وتقييم نقدي، لا اتهام.',
   '5.1 و5.2 السرية: استخدام مشروع، احترام ملكية، حماية تقنية.',
   'السرية تستمر بعد انتهاء المهمة وبعد ترك العمل.']},
 {'type':'note','t':'أخطاء شائعة: تقليص الاختبار لضيق الوقت دون توثيق؛ تكليف مراجع بلا كفاءة «لأنه متاح»؛ مشاركة أوراق العمل بلا صلاحيات؛ تفسير الشك المهني كاتهام؛ والخلط بين الإبلاغ النظامي والإفشاء.'},
]

s6 = [
 {'type':'p','t':'الكفاءة تُقاس بالفجوة بين متطلبات الخطة وكفاءات الفريق وتُغلق بتدريب أو استقدام. العناية الواجبة تُقاس بقرار موثّق يوازن التكلفة والمنفعة واحتمال الخطأ. الشك المهني عقل ناقد غير متحيّز. والسرية التزام مستمر يشمل الاستخدام والحماية والاحتفاظ.'},
 {'type':'ul','items':[
   'الفجوة في الكفاءة تُغلق بتدريب أو خبير، لا بمحاولة.',
   'العناية قرار تكلفة ومنفعة موثّق.',
   'تقليص النطاق يجوز إذا كان معلنًا وموثقًا.',
   'الشك المهني يطلب دليلًا إضافيًا قبل أي اتهام.',
   'حماية المعلومات مسؤولية تقنية وسلوكية.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل الفريق يفتقد كفاءة لازمة؟','تدريب أو استقدام خبير (3.1)'],
   ['هل الوقت لا يكفي؟','توثيق النطاق المخفض وإبلاغ الجهة المعنية، لا تقليص صامت'],
   ['هل التفسير الإداري غير مقنع؟','طلب دليل إضافي من مصدر مستقل (4.3)'],
   ['هل المعلومة حساسة؟','صلاحيات محدودة وتشفير وسجل وصول (5.2)'],
   ['هل العمل لا يتوافق مع المعايير؟','إفصاح عن عدم التوافق وأثره (4.1)']]},
]

ar['mcq'] = [
 {'q':'فريق المراجعة غير قادر على قراءة عقود تقنية المعلومات في مهمة قادمة. ما الإجراء الصحيح؟',
  'opts':['تنفيذ المهمة بأقل جهد ممكن',
          'تغطية الفجوة بتدريب أو استقدام خبير (3.1)',
          'تأجيل المهمة بلا إبلاغ',
          'حذف البند من نطاق المهمة دون توثيق'],
  'a':1,
  'why':'المعيار 3.1 يطلب معارف ومهارات تُطوَّر أو تُستقدم. الفجوة تُغلق بتدريب أو خبير، لا بحذف البند أو التنفيذ بلا كفاءة.'},
 {'q':'ما المقصود بالعناية المهنية الواجبة في المعيار 4.2؟',
  'opts':['فحص كل المعاملات دون استثناء',
          'جهد يوازن التكلفة والمنفعة واحتمال الخطأ وأهمية الموضوع',
          'إصدار استنتاج سريع لإرضاء الإدارة',
          'تفويض العمل كله لخبير خارجي'],
  'a':1,
  'why':'العناية الواجبة جهد مهني متناسب مع المخاطر والتكلفة والمنفعة، وليس فحصًا شاملًا لكل معاملة. المعيار يذكر صراحة تقييم التكلفة مقابل المنفعة المحتملة.'},
 {'q':'مدير مهمة يريد تقليص الاختبار من ٣٢٠ إلى ٢٤٠ ساعة لتوفير الوقت. ما التصرف الأنسب؟',
  'opts':['التنفيذ الفوري لأن الوقت أهم',
          'توثيق النطاق المخفض وأثره وإبلاغ صاحب القرار',
          'إخفاء التغيير عن المشرف',
          'توسيع النطاق بدلًا من تقليصه دون مبرر'],
  'a':1,
  'why':'التقليص ليس ممنوعًا، لكنه يجب أن يكون قرارًا موثقًا ومعلنًا مع بيان أثره على التغطية، لا تقليصًا صامتًا يضعف العناية.'},
 {'q':'أي مما يلي يمثل الشك المهني الصحيح؟',
  'opts':['افتراض أن كل إدارة تحاول الغش',
          'طلب دليل إضافي من مصدر مستقل قبل قبول التفسير',
          'قبول التفسير الإداري لتوفير الوقت',
          'إبلاغ الجهات الخارجية مباشرة'],
  'a':1,
  'why':'الشك المهني تقييم نقدي يدفع للحصول على دليل كافٍ من مصدر موثوق، لا اتهام مسبق ولا قبول بلا تحقق.'},
 {'q':'ملف أوراق عمل مشترك على قرص مفتوح لكل الفريق. ما المخالفة الأساسية؟',
  'opts':['مخالفة الكفاءة (3.1)',
          'مخالفة حماية المعلومات (5.2)',
          'مخالفة الاستقلالية (7.1)',
          'مخالفة التطوير المهني (3.2)'],
  'a':1,
  'why':'الوصول غير المقيد لبيانات المهمة يخالف واجب حماية المعلومات. المعالجة: صلاحيات محدودة، تشفير، وسجل وصول.'},
 {'q':'ما الذي يطلبه المعيار 3.2؟',
  'opts':['تدريب سنوي اختياري',
          'تطوير مهني مستمر يواكب مسؤوليات الوظيفة',
          'الحصول على شهادة CIA فقط',
          'حضور مؤتمر واحد كل خمس سنوات'],
  'a':1,
  'why':'3.2 يطلب تطويرًا مهنيًا مستمرًا يحافظ على الكفاءة ويواكب المتطلبات، ويُخطَّط له ويُوثَّق.'},
 {'q':'مراجع استخدم قائمة عملاء من بيانات مهمة سابقة للبحث عن فرصة عمل. ما المبدأ المخالف؟',
  'opts':['الكفاءة','العناية المهنية','استخدام المعلومات للغرض المشروع (5.1)','الشك المهني'],
  'a':2,
  'why':'بيانات المهمة تُستخدم للغرض الذي جُمعت له فقط. استخدامها لمصلحة شخصية مخالفة صريحة للسرية وواجب استخدام المعلومات.'},
 {'q':'عند وجود عدم توافق مع المعايير في مهمة، ما المطلوب وفق 4.1؟',
  'opts':['إخفاء الأمر لتفادي المساءلة',
          'الإفصاح عن عدم التوافق وأثره على المهمة',
          'إعادة المهمة كاملة بلا إبلاغ',
          'تعديل التقرير لإخفاء الأثر'],
  'a':1,
  'why':'4.1 يطلب الالتزام بالمعايير، وعند وجود عدم توافق يطلب الإفصاح عنه وبيان أثره على النتائج والاستنتاجات.'},
]

en = {}
en['title'] = 'Competency, due professional care and confidentiality'
en['sub'] = ('Part 1 · Section B — the knowledge, skills and competencies required and how they are developed or procured, '
             'due professional care and cost versus benefit, professional skepticism, and confidentiality and information '
             'protection (Standards 3.1, 3.2, 4.1, 4.2, 4.3, 5.1 and 5.2).')

en['tree'] = [
 {'t': 'Competency (3.1) and development (3.2)', 'kids': [
   'Knowledge, skills and abilities to fulfil responsibilities',
   'Skills: communication, critical thinking, research, negotiation, relationships, change',
   'Professional curiosity and continuous learning',
   'Continuing professional development']},
 {'t': 'Due professional care (4.2)', 'kids': [
   'Assessing strategy and objectives',
   'Assessing the adequacy and effectiveness of governance, risk and control',
   'Weighing cost against potential benefit',
   'The likelihood of error, fraud and non-compliance']},
 {'t': 'Professional skepticism (4.3)', 'kids': [
   'An unbiased mental attitude',
   'Critical assessment of information reliability',
   'Verify rather than accept',
   'Balance: skepticism without accusation']},
 {'t': 'Confidentiality (5.1, 5.2)', 'kids': [
   'Use information only for legitimate purposes',
   'Respect privacy and ownership',
   'Protect information and its tools',
   'Comply with laws and policies']},
 {'t': 'Conformance (4.1)', 'kids': [
   'Work to the Standards on every engagement',
   'Disclose any non-conformance and its effect',
   'Documentation as evidence of care']},
]

en_s1 = [
 {'type':'p','t':'Three professional requirements move together: be competent, work with due care, and keep confidences. Competence without care produces fast, shallow work; care without competence produces effort in the wrong direction; and both without confidentiality destroy the organization’s trust and turn the auditor into a risk source.'},
 {'type':'p','t':'Due professional care is not “maximum possible effort”; it is the effort that balances cost against benefit, the likelihood of error and the significance of the matter. The auditor does not test every transaction but tests enough to support a conclusion, and documents why that was enough.'},
 {'type':'note','t':'Rule: due care is judged by what a prudent auditor would do in the same circumstances, not by the outcome. An engagement that reached a wrong conclusion is not automatically negligent, and one that reached a right conclusion may still have skipped care.'},
]

en_s2 = [
 {'type':'h','t':'1) Competency: knowledge and skills (Standard 3.1)'},
 {'type':'p','t':'The Standard requires the function to possess, or procure, the knowledge, skills and abilities needed. The skills are not only accounting: written and verbal communication, critical thinking and problem solving, research, persuasion and negotiation, relationship building, change management and professional curiosity. Exam questions present a situation (for example a team that cannot read a technical contract) and ask for the action: train, bring in an expert, or use external supervision, never “try with less”.'},
 {'type':'p','t':'Continuing professional development (3.2) is a duty, not an option. In practice: an annual development plan, training hours, certifications and knowledge sharing inside the team. The practical indicator is comparing next year’s plan requirements with the team’s current competencies and closing the gap by training or recruitment.'},
 {'type':'h','t':'2) Due professional care (Standard 4.2)'},
 {'type':'ul','items':[
   'Understand the organization’s strategy and objectives, because risk is measured against objectives.',
   'Assess the adequacy and effectiveness of governance, risk management and control, not the existence of documents.',
   'Weigh the cost of the engagement against its potential benefit.',
   'Estimate the likelihood of error, fraud and non-compliance and their effect.',
   'Keep evidence that professional judgement rested on sufficient information.']},
 {'type':'h','t':'3) Professional skepticism (Standard 4.3)'},
 {'type':'p','t':'Professional skepticism is an unbiased mental attitude that critically assesses reliability. In practice: do not accept an explanation without evidence, verify where numbers came from, and ask for source documents rather than summaries. But skepticism is not accusation: an auditor who starts from the assumption that everyone is lying spends resources in the wrong place and loses management’s cooperation.'},
 {'type':'h','t':'4) Confidentiality and information protection (Standards 5.1 and 5.2)'},
 {'type':'table','title':'What confidentiality requires in practice',
  'head':['Principle','Application','Common breach'],
  'rows':[
   ['Use for legitimate purposes','No use of engagement data for any other purpose','Using a supplier list to look for a job'],
   ['Respect ownership','Information belongs to the organization','Keeping a permanent copy on a personal device'],
   ['Privacy','Protect personal and customer data','Emailing a customer file unencrypted'],
   ['Protection','Access controls, encryption, backups, secure disposal','Sharing the workpaper folder with the whole team'],
   ['Compliance','Data protection law and organization policy','Ignoring breach reporting requirements']]},
 {'type':'p','t':'Confidentiality survives the engagement and the job. It does not prevent reporting a legal breach to the authorized level, because a statutory report is a legitimate channel, not a disclosure.'},
]

en_s3 = [
 {'type':'p','t':'Due care questions present time or resource pressure and ask for the response. The rule: never reduce care silently. Either resources are added, or scope is formally reduced, documented and reported. A narrow scope that is disclosed beats a wide scope that is faked.'},
 {'type':'table','title':'Indicators of care versus neglect',
  'head':['Care','Neglect'],
  'rows':[
   ['A written work programme tied to engagement objectives','Open-ended work with no programme'],
   ['Documented professional judgement and scope decisions','Oral, undocumented decisions'],
   ['Supervisory review before issue','No review before the report'],
   ['An expert engaged where competence is short','Technical work attempted without expertise'],
   ['Cost versus benefit assessed before expanding','Scope expanded with no rationale'],
   ['Engagement data encrypted and access controlled','Files open on shared drives']]},
 {'type':'p','t':'In skepticism questions the right answer is usually “obtain additional evidence from an independent source”, not “accept the explanation” and not “report fraud”. Escalation follows a failure to obtain convincing evidence.'},
]

en_s4 = [
 {'type':'p','t':'A three-person internal audit team, an engagement plan of 320 hours and an engagement budget of SAR 110,000 (about SAR 340 per hour). The engagement manager proposed cutting testing to 240 hours to save time, one auditor is not qualified to read IT contracts, and the workpaper folder sits on an open network drive for the whole team.'},
 {'type':'table','title':'Situation, analysis, decision',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['Cutting testing from 320 to 240 hours','A silent reduction of care with no documented decision','Document the reduced scope and its effect and report it'],
   ['An auditor unqualified for IT contracts','A competency gap (3.1)','Engage an expert or train before the engagement'],
   ['A workpaper folder open to everyone','A confidentiality risk (5.2)','Restrict access, encrypt and log access']]},
 {'type':'calc','title':'The cost of care against its benefit',
  'lines':[
   ['Original plan: 320 hours × SAR 340','SAR 108,800'],
   ['Reduced plan: 240 hours × SAR 340','SAR 81,600'],
   ['Direct saving','SAR 27,200'],
   ['Potential exposure in the uncovered risk','SAR 1,500,000'],
   ['Estimated likelihood of that error','10%'],
   ['Expected uncovered loss','SAR 150,000'],
   ['Economic decision','No saving: expected loss is 5.5 times the saving']]},
 {'type':'p','t':'Wording: “Cutting 80 hours saves SAR 27,000 and leaves an exposure with an expected value of SAR 150,000. We propose keeping 320 hours, or reducing scope formally and reporting the effect to the audit committee.”'},
 {'type':'note','t':'Due care is not a slogan: it is a documented cost-benefit decision. That is exactly the shape of the exam question, a saving figure against an exposure figure.'},
]

en_s5 = [
 {'type':'ul','items':[
   '3.1 competency: knowledge and skills developed or procured, not accounting only.',
   '3.2 continuing development: an annual plan and closed gaps.',
   '4.1 conformance: work to the Standards and disclose non-conformance.',
   '4.2 care: strategy, governance and control, cost versus benefit, likelihood of error and fraud.',
   '4.3 skepticism: an unbiased, critical assessment, not an accusation.',
   '5.1 and 5.2 confidentiality: legitimate use, respect for ownership, technical protection.',
   'Confidentiality continues after the engagement and after leaving the job.']},
 {'type':'note','t':'Common mistakes: cutting testing for time without documenting it; assigning unqualified staff “because they are available”; sharing workpapers without access controls; reading skepticism as accusation; confusing statutory reporting with disclosure.'},
]

en_s6 = [
 {'type':'p','t':'Competency is measured by the gap between plan requirements and team capability, closed by training or procurement. Due care is a documented decision balancing cost, benefit and likelihood of error. Professional skepticism is a critical, unbiased mind. Confidentiality is a continuing duty covering use, protection and retention.'},
 {'type':'ul','items':[
   'A competency gap is closed by training or an expert, not by trying harder.',
   'Due care is a documented cost-benefit decision.',
   'Scope may be reduced when it is disclosed and documented.',
   'Skepticism asks for more evidence before any accusation.',
   'Information protection is both a technical and a behavioural duty.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Is the team missing a required competency?','Train or procure an expert (3.1)'],
   ['Is there not enough time?','Document the reduced scope and report it; never cut silently'],
   ['Is the management explanation unconvincing?','Obtain additional evidence from an independent source (4.3)'],
   ['Is the information sensitive?','Restrict access, encrypt and log (5.2)'],
   ['Does the work not conform to the Standards?','Disclose the non-conformance and its effect (4.1)']]},
]

en['mcq'] = [
 {'q':'The audit team cannot read IT contracts needed for an upcoming engagement. What is the right action?',
  'opts':['Deliver the engagement with minimum effort',
          'Close the gap by training or engaging an expert (3.1)',
          'Postpone without informing anyone',
          'Drop the item from scope without documentation'],
  'a':1,
  'why':'Standard 3.1 requires knowledge and skills to be developed or procured. The gap is closed by training or an expert, not by removing the item or working without competence.'},
 {'q':'What does due professional care mean under Standard 4.2?',
  'opts':['Testing every transaction without exception',
          'Effort balancing cost and benefit, likelihood of error and the significance of the matter',
          'Issuing a quick conclusion to satisfy management',
          'Delegating all work to an external expert'],
  'a':1,
  'why':'Due care is proportionate professional effort. The Standard explicitly includes assessing the costs relative to the potential benefits of an engagement.'},
 {'q':'An engagement manager wants to cut testing from 320 to 240 hours to save time. What is the most appropriate action?',
  'opts':['Do it immediately because time matters most',
          'Document the reduced scope and its effect and report it to the decision maker',
          'Keep the change from the supervisor',
          'Expand scope instead with no rationale'],
  'a':1,
  'why':'Reduction is allowed, but it must be a documented, disclosed decision with its coverage effect, not a silent cut that weakens care.'},
 {'q':'Which behaviour reflects proper professional skepticism?',
  'opts':['Assuming every manager is attempting fraud',
          'Obtaining additional evidence from an independent source before accepting an explanation',
          'Accepting management’s explanation to save time',
          'Reporting directly to external regulators'],
  'a':1,
  'why':'Skepticism is a critical assessment that drives obtaining sufficient, reliable evidence, not a presumption of wrongdoing and not uncritical acceptance.'},
 {'q':'The workpaper folder is shared on an open drive for the whole team. Which requirement is breached?',
  'opts':['Competency (3.1)',
          'Protection of information (5.2)',
          'Independence (7.1)',
          'Continuing development (3.2)'],
  'a':1,
  'why':'Unrestricted access to engagement data breaches the duty to protect information. The fix is restricted access, encryption and access logging.'},
 {'q':'What does Standard 3.2 require?',
  'opts':['Optional annual training',
          'Continuing professional development that maintains the function’s capabilities',
          'Holding the CIA designation only',
          'Attending one conference every five years'],
  'a':1,
  'why':'3.2 requires ongoing development that keeps the function’s knowledge and skills current, planned and documented.'},
 {'q':'An auditor used a client list from prior engagement data to look for a job. Which principle is breached?',
  'opts':['Competency','Due professional care','Use of information for legitimate purposes (5.1)','Professional skepticism'],
  'a':2,
  'why':'Engagement information may be used only for the purpose it was gathered for. Using it for personal benefit is a direct breach of confidentiality.'},
 {'q':'When work does not conform to the Standards, what does 4.1 require?',
  'opts':['Conceal it to avoid accountability',
          'Disclose the non-conformance and its effect on the engagement',
          'Redo the engagement with no disclosure',
          'Amend the report to hide the effect'],
  'a':1,
  'why':'4.1 requires conformance and, where it is not achieved, disclosure of the non-conformance and its effect on results and conclusions.'},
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

d = {'slug':'c1-05','crumb_ar':'الجزء الأول · القسم ب · الموضوع ٥','crumb_en':'Part 1 · Section B · Topic 5',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-05.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
