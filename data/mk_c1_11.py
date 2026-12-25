# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'التحقيق في الغش وأدوار المراجع الداخلي'
ar['sub'] = ('الجزء الأول · القسم د — دور وظيفة المراجعة الداخلية في التحقيقات، تقنيات المقابلة والتحقيق، '
             'أساليب اختبار الغش وتحليل البيانات، التنسيق مع المحققين ومراجعة نتائج التحقيقات السابقة، '
             'وحدود الدور والاستقلالية أثناء التحقيق.')

ar['tree'] = [
 {'t': 'دور المراجعة الداخلية', 'kids': [
   'ليست المحقق الافتراضي في كل حالة',
   'تساند التحقيق وتقدم خبرة رقابية',
   'قد تقود التحقيق إذا كانت مؤهلة ومخوّلة',
   'تحفظ الاستقلالية وتبتعد عن قرار العقوبة']},
 {'t': 'المقابلات', 'kids': [
   'تخطيط مسبق وأدلة جاهزة',
   'أسئلة مفتوحة ثم مغلقة',
   'شاهد مقابل موضوع التحقيق',
   'توثيق وتوقيع المحضر']},
 {'t': 'تقنيات التحقيق', 'kids': [
   'جمع المستندات والأدلة الرقمية',
   'سلسلة الحفظ (chain of custody)',
   'تحليل البيانات والأنماط',
   'التحقق من الأطراف الخارجية والسجلات العامة']},
 {'t': 'أساليب اختبار الغش', 'kids': [
   'تحليل الاستثناءات والتكرار',
   'فحص الأطراف ذات العلاقة',
   'جرد وزيارات مفاجئة',
   'اختبارات على مستوى المجتمع بالكامل (CAAT)']},
 {'t': 'التنسيق والاستفادة', 'kids': [
   'مراجعة تقييمات المخاطر السابقة',
   'مراجعة نتائج التحقيقات والاتجاهات',
   'تحليل بلاغات المخبرين',
   'تنسيق مع الإدارة القانونية والموارد البشرية']},
]

s1 = [
 {'type':'p','t':'حين يُكتشف غش، السؤال الأول ليس «من الفاعل؟» بل «من المسؤول عن التحقيق؟». في معظم المنشآت التحقيق مسؤولية إدارية/قانونية، والمراجعة الداخلية تشارك بخبرتها الرقابية وتوثيقها، وقد تقوده إذا كانت مؤهلة ومخوّلة ومستقلة عن الواقعة.'},
 {'type':'p','t':'الخطر المهني الأكبر أن يتحول المراجع إلى محقق وقاضٍ في الوقت نفسه: يحقق ثم يوصي بالعقوبة ثم يشهد. هذا يخلط الأدوار ويضعف الموقف القانوني إذا وصل الأمر للمحكمة، لأن التحقيق يحتاج إجراءات حفظ دليل ومقابلات موثقة بشكل صحيح.'},
 {'type':'note','t':'قاعدة: المراجع يوثّق ويحفظ الدليل ويساند، ولا يقرر العقوبة ولا يواجه المشتبه به بلا تخطيط وموافقة الجهة المخوّلة.'},
]

s2 = [
 {'type':'h','t':'١) دور وظيفة المراجعة الداخلية في التحقيق'},
 {'type':'table','title':'الدور حسب الحالة',
  'head':['الحالة','دور المراجعة الداخلية'],
  'rows':[
   ['مؤشر غش أثناء مهمة عادية','توثيق المؤشر، إبلاغ المدير التنفيذي، وقف الإجراءات المؤثرة على الدليل'],
   ['تحقيق تقوده الإدارة القانونية','تقديم تحليل البيانات والخبرة الرقابية ومراجعة الأدلة'],
   ['تحقيق بقيادة المراجعة الداخلية','يجوز إذا كانت الوظيفة مؤهلة ومخوّلة ومستقلة، وبإشراف المجلس'],
   ['مراجعة نتائج التحقيق','تقييم كفاية الإجراءات والضوابط الموصى بها'],
   ['إصلاح الضابط بعد الحادث','توصية تصميمية ومتابعة تنفيذ']]},
 {'type':'h','t':'٢) تقنيات المقابلة'},
 {'type':'ul','items':[
   'التخطيط: من يُقابل، بأي ترتيب، وما الدليل الجاهز قبل السؤال.',
   'البدء بأسئلة مفتوحة (ماذا يحدث في هذه العملية؟) ثم أسئلة مغلقة عند الحاجة للتفاصيل.',
   'عدم كشف كل ما تعرفه في البداية، لتفادي تعديل الرواية.',
   'الفصل بين الشاهد (لديه معلومات) والموضوع (قد يكون متورطًا).',
   'الاستماع أكثر من الكلام، وتسجيل الوقائع لا الاستنتاجات.',
   'توثيق المحضر وقراءته وتوقيعه، وعدم التلويح بالعقوبة.',
   'إشراك الإدارة القانونية عند احتمال مسار جنائي أو تأديبي.']},
 {'type':'h','t':'٣) تقنيات التحقيق وحفظ الدليل'},
 {'type':'p','t':'الدليل في قضايا الغش هش: ملف يمكن حذفه، بريد يمكن حذفه، سجل نظام يمكن تعديله. لذلك أول خطوة عملية هي الحفظ: نسخة من السجلات، سجل استلام وتسليم موقّع (سلسلة الحفظ)، وتوثيق كل من لمس الدليل ومتى. الدليل الذي لا تُثبت سلسلة حفظه يفقد قيمته أمام المحكمة أو لجنة التأديب.'},
 {'type':'table','title':'أنواع الأدلة وقيمتها',
  'head':['النوع','أمثلة','قوة الاستدلال'],
  'rows':[
   ['مستند أصلي موقّع','أمر شراء، فاتورة، عقد','عالية إذا ثبتت سلسلة الحفظ'],
   ['سجل نظام','سجل تغييرات، سجل دخول، سجل صلاحيات','عالية إذا كان النظام محميًا'],
   ['دليل رقمي','بريد، ملفات، صور','متوسطة إلى عالية حسب الحفظ'],
   ['شهادة شاهد','محضر مقابلة','متوسطة، تحتاج تقاطعًا'],
   ['تحليل بيانات','أنماط وتكرار وشذوذ','مؤشر قوي يحتاج تأكيدًا بمستند']]},
 {'type':'h','t':'٤) أساليب اختبار الغش'},
 {'type':'ul','items':[
   'تحليل المجتمع بالكامل بدل العينة: كل الفواتير، كل الموردين، كل التغييرات.',
   'اختبار التكرار: فواتير مكررة، دفعات بنفس المبلغ في نفس اليوم.',
   'اختبار الأطراف ذات العلاقة: تطابق عناوين أو حسابات أو أرقام هواتف.',
   'اختبار التوقيت: معاملات قبل الإغلاق أو في نهاية الأسبوع أو بعد ساعات العمل.',
   'جرد وزيارات مفاجئة للمواقع عالية المخاطر.',
   'مقارنة الأسعار بعروض سوقية أو مصادر خارجية.']},
 {'type':'h','t':'٥) التنسيق والاستفادة من التاريخ'},
 {'type':'p','t':'قبل تصميم إجراءات الغش، يُراجع المراجع: تقييم مخاطر الغش الحالي، ونتائج التحقيقات السابقة واتجاهاتها، وبلاغات المخبرين وتحليلها، وملاحظات المدقق الخارجي والجهة التنظيمية. الأنماط المتكررة في التاريخ هي أفضل دليل على أين يجب أن يتركز الاختبار.'},
]

s3 = [
 {'type':'p','t':'في أسئلة التحقيق، المطلوب غالبًا «ما الإجراء الأول؟». الإجراء الأول دائمًا حفظ الدليل وتأمينه، لا المواجهة ولا استجواب المشتبه به. بعد الحفظ يأتي التخطيط والتحليل ثم المقابلات.'},
 {'type':'table','title':'الموقف والإجراء الأول',
  'head':['الموقف','الإجراء الأول'],
  'rows':[
   ['موظف يبدو أنه يعدّل ملفات الموردين','حفظ نسخة من السجلات وسجل التغييرات قبل أي إبلاغ واسع'],
   ['شكوى ضد مدير كبير','حفظ الدليل وإبلاغ لجنة المراجعة أو القناة المستقلة'],
   ['مقابلة موظف متورط محتمل','تخطيط وترتيب المقابلة مع الجهة المخوّلة وقانوني'],
   ['اكتشاف تحويل بنكي مشبوه','وقف الدفعات المماثلة وتوثيق سلسلة الحفظ'],
   ['بلاغ بغش في فرع بعيد','تحليل بيانات الفرع قبل زيارة ميدانية مفاجئة']]},
 {'type':'p','t':'الخطأ الشائع: أن يبدأ المراجع بالمقابلة، فيتيح للمتورط تعديل السجلات أو الاتفاق مع آخرين. الترتيب الصحيح: حفظ، تحليل، تخطيط، مقابلة، توثيق، تقرير.'},
]

s4 = [
 {'type':'p','t':'شركة: تحليل بيانات كشف أن موظفًا في المشتريات عدّل بيانات بنكية لثلاثة موردين خلال ٦ أشهر، وأن أحد التحويلات بلغ ٤٨٠ ألف ريال. المراجع أراد مقابلة الموظف فورًا، وطلب المدير المالي «معالجة الأمر بهدوء قبل ما نبلغ المجلس».'},
 {'type':'table','title':'الموقف والإجراء',
  'head':['الموقف','التحليل','القرار'],
  'rows':[
   ['تعديل بيانات بنكية لثلاثة موردين','مؤشر قوي على تحويل مدفوعات','حفظ سجلات التغيير والسجلات البنكية أولًا'],
   ['طلب المدير المالي التهدئة','محاولة تأخير قد تتلف الدليل','توثيق الطلب وإبلاغ لجنة المراجعة'],
   ['مقابلة فورية مقترحة','تتيح تعديل السجلات والتنسيق','تأجيل المقابلة حتى استكمال الحفظ والتحليل'],
   ['تحويل ٤٨٠ ألفًا','تقدير التعرض المالي','تتبع التحويل والتحقق من الموردين الثلاثة']]},
 {'type':'calc','title':'خط الزمن والتكلفة',
  'lines':[
   ['الحفظ والتوثيق','يوم واحد'],
   ['تحليل البيانات والسجلات البنكية','٣ أيام'],
   ['التحقق من الموردين الثلاثة','٢ أيام'],
   ['المقابلات','٢ أيام'],
   ['التقرير','يوم'],
   ['إجمالي المدة','٩ أيام عمل'],
   ['ساعات الفريق (٦ ساعات يوميًا)','٥٤ ساعة × ٣٤٠ ريالًا = ١٨٬٣٦٠ ريالًا'],
   ['التعرض المحتمل','٤٨٠٬٠٠٠ ريال']]},
 {'type':'p','t':'التوصية بعد إثبات الواقعة: إصلاح ضابط تغيير البيانات البنكية (اعتماد مزدوج + إشعار للمورد عبر قناة مستقلة + تأخير ٢٤ ساعة قبل التنفيذ)، ومراجعة كل التغييرات المماثلة على مستوى الشركة، وتقرير للمجلس يشمل الأثر والإجراء.'},
 {'type':'note','t':'لاحظ أن التوصية تعالج الآلية التي سُمح بها بالتعديل، لا سلوك الموظف فقط. هذا هو مستوى التوصية الذي تريده أسئلة الجزء الأول.'},
]

s5 = [
 {'type':'ul','items':[
   'التحقيق مسؤولية إدارية/قانونية، والمراجعة تساند أو تقود عند التأهيل والتخويل.',
   'أول إجراء: حفظ الدليل وسلسلة الحفظ.',
   'المقابلة: تخطيط، أسئلة مفتوحة، فصل الشاهد عن الموضوع، توثيق وتوقيع.',
   'الاختبار: تحليل المجتمع كاملًا، التكرار، الأطراف ذات العلاقة، التوقيت.',
   'الاستفادة من التاريخ: تقييمات سابقة، تحقيقات، بلاغات، ملاحظات خارجية.',
   'المراجع لا يقرر العقوبة ولا يواجه بلا تخطيط.']},
 {'type':'note','t':'أخطاء شائعة: البدء بالمقابلة؛ إبلاغ واسع قبل الحفظ؛ قبول طلب «تهدئة» من إدارة قد تكون طرفًا؛ والاكتفاء بعينة صغيرة بدل تحليل المجتمع كاملًا.'},
]

s6 = [
 {'type':'p','t':'التحقيق في الغش عملية منظمة: حفظ دليل، تحليل، تخطيط، مقابلة، توثيق، تقرير، ثم إصلاح الضابط. دور المراجع الداخلي محدد ومرن: مساندة أو قيادة عند التأهيل، مع الحفاظ على الاستقلالية وعدم تولي العقوبة.'},
 {'type':'ul','items':[
   'حفظ الدليل قبل أي خطوة أخرى.',
   'المقابلة أداة لجمع معلومات لا لإثبات ذكاء المحقق.',
   'تحليل البيانات الكامل يكشف ما لا تكشفه العينة.',
   'التاريخ المؤسسي يحدد أين تُركّز الاختبارات.',
   'التوصية تعالج الضابط الذي سمح بالواقعة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما أول إجراء عند الاشتباه؟','حفظ الدليل وسلسلة الحفظ'],
   ['من يقود التحقيق؟','الجهة المخوّلة (إدارية/قانونية)، وقد تقوده المراجعة إذا كانت مؤهلة ومستقلة'],
   ['كيف تُدار المقابلة؟','تخطيط، أسئلة مفتوحة، توثيق وتوقيع، وبحضور قانوني عند اللزوم'],
   ['ما أسلوب الاختبار الأقوى؟','تحليل المجتمع كاملًا مع اختبارات تكرار وعلاقات وتوقيت'],
   ['ماذا بعد إثبات الواقعة؟','إصلاح الضابط، تقييم الأثر، تقرير للمجلس']]},
]

ar['mcq'] = [
 {'q':'ما الإجراء الأول عند اكتشاف مؤشر غش في تعديل بيانات بنكية؟',
  'opts':['مقابلة الموظف فورًا',
          'حفظ السجلات والدليل وسلسلة الحفظ',
          'إبلاغ كل الإدارة',
          'إبلاغ الجهة التنظيمية'],
  'a':1,
  'why':'الدليل هش وقد يُعدّل أو يُحذف. الحفظ والتوثيق أولًا، ثم التحليل والتخطيط والمقابلة.'},
 {'q':'أي مما يلي يصف دور المراجعة الداخلية في التحقيق وصفًا صحيحًا؟',
  'opts':['تقود كل تحقيق دائمًا',
          'تساند بخبرتها وقد تقود عند التأهيل والتخويل مع حفظ الاستقلالية',
          'تقرر العقوبات التأديبية',
          'تتجنب أي مشاركة'],
  'a':1,
  'why':'الدور مرن ومحدد: مساندة أو قيادة بشروط، دون تولي العقوبة ودون تجنب المسؤولية المهنية.'},
 {'q':'أي أسلوب مقابلة هو الأنسب في بداية اللقاء؟',
  'opts':['أسئلة اتهامية مباشرة',
          'أسئلة مفتوحة لفهم العملية ثم أسئلة مغلقة للتفاصيل',
          'إظهار كل الأدلة في البداية',
          'طلب اعتراف مكتوب'],
  'a':1,
  'why':'الأسئلة المفتوحة تبني الفهم وتكشف التناقضات، ثم تأتي الأسئلة المغلقة للتفاصيل. الاتهام المباشر وإظهار كل الدليل يضعفان التحقيق.'},
 {'q':'ما المقصود بسلسلة الحفظ (chain of custody)؟',
  'opts':['ترتيب المقابلات',
          'توثيق من حصل على الدليل ومتى وكيف انتقل بين الأيدي',
          'ترتيب الملفات في النظام',
          'إجراءات النسخ الاحتياطي'],
  'a':1,
  'why':'سلسلة الحفظ توثق مسار الدليل وتمنع الطعن في سلامته. بدونها يفقد الدليل قيمته أمام المحكمة أو لجنة التأديب.'},
 {'q':'أي اختبار يكشف الموردين الوهميين بفعالية أكبر؟',
  'opts':['عينة من ٢٥ فاتورة',
          'تحليل كل الموردين بحثًا عن عناوين أو حسابات أو أرقام هواتف متطابقة',
          'مقابلة مدير المشتريات',
          'مراجعة سياسة المشتريات'],
  'a':1,
  'why':'المورد الوهمي يكشفه التحليل الكامل للعلاقات والتطابقات، لا عينة صغيرة ولا مقابلة ولا سياسة.'},
 {'q':'مدير مالي يطلب «معالجة الأمر بهدوء قبل إبلاغ المجلس». ما التصرف الصحيح؟',
  'opts':['الموافقة لتجنب الإحراج',
          'توثيق الطلب وإبلاغ لجنة المراجعة',
          'تأجيل التحقيق شهرًا',
          'إغلاق الملف إذا ثبت صغر المبلغ'],
  'a':1,
  'why':'طلب تأخير الإبلاغ في واقعة غش تهديد للنزاهة، خاصة إذا كانت الإدارة قد تكون طرفًا. التوثيق والإبلاغ للمجلس هو المسار.'},
 {'q':'ما الفائدة الأساسية من مراجعة نتائج التحقيقات السابقة واتجاهاتها؟',
  'opts':['إطالة التقرير',
          'تحديد أين تتركز الاختبارات والضوابط التي تحتاج إصلاحًا',
          'إثبات كفاءة الإدارة',
          'تقليل عدد الموظفين'],
  'a':1,
  'why':'التاريخ يكشف الأنماط والمناطق المتكررة، فيوجه الاختبار والموارد إلى أعلى مخاطر فعلية.'},
 {'q':'بعد إثبات واقعة تحويل مشبوه، ما التوصية الأنسب؟',
  'opts':['معاقبة الموظف فقط',
          'إصلاح ضابط تغيير البيانات البنكية باعتماد مزدوج وإشعار مستقل وتأخير تنفيذ، مع مراجعة كل التغييرات المماثلة',
          'زيادة عدد الموظفين في المشتريات',
          'تعميم داخلي بأهمية الأمانة'],
  'a':1,
  'why':'التوصية الفعالة تغلق الآلية التي سُمح بها بالتعديل، وتفحص النطاق الكامل للتغييرات المماثلة، لا الفاعل وحده.'},
]

en = {}
en['title'] = 'Fraud investigation and the internal auditor’s role'
en['sub'] = ('Part 1 · Section D — the internal audit function’s role in investigations, interviewing and investigation '
             'techniques, fraud testing and data analysis, coordination with investigators and prior investigation '
             'results, and the boundaries of the role during an investigation.')

en['tree'] = [
 {'t': 'Internal audit’s role', 'kids': [
   'Not the default investigator in every case',
   'Supports the investigation with control expertise',
   'May lead when qualified and authorized',
   'Preserves independence and stays out of punishment decisions']},
 {'t': 'Interviews', 'kids': [
   'Plan first, with evidence ready',
   'Open questions, then closed questions',
   'Witness versus subject',
   'Document and sign the record']},
 {'t': 'Investigation techniques', 'kids': [
   'Collect documents and digital evidence',
   'Chain of custody',
   'Data and pattern analysis',
   'Verify third parties and public records']},
 {'t': 'Fraud testing methods', 'kids': [
   'Exception and duplication analysis',
   'Related-party screening',
   'Surprise counts and visits',
   'Full-population testing (CAATs)']},
 {'t': 'Coordination and history', 'kids': [
   'Review prior fraud risk assessments',
   'Review investigation results and trends',
   'Analyse whistleblower reports',
   'Coordinate with legal and HR']},
]

en_s1 = [
 {'type':'p','t':'When fraud is discovered, the first question is not “who did it?” but “who is responsible for the investigation?”. In most organizations investigation is a management and legal responsibility, and internal audit contributes control expertise and documentation; it may lead where it is qualified, authorized and independent of the matter.'},
 {'type':'p','t':'The greatest professional risk is the auditor becoming investigator, judge and witness at once: investigating, recommending punishment, then testifying. That mixes roles and weakens the legal position if the matter reaches court, because an investigation needs proper evidence preservation and correctly documented interviews.'},
 {'type':'note','t':'Rule: the auditor documents, preserves evidence and supports; it does not decide punishment or confront a suspect without planning and the authority’s approval.'},
]

en_s2 = [
 {'type':'h','t':'1) The internal audit function’s role in an investigation'},
 {'type':'table','title':'Role by situation',
  'head':['Situation','Internal audit role'],
  'rows':[
   ['An indicator found during a routine engagement','Document it, report to the CAE, and stop actions that could affect evidence'],
   ['An investigation led by legal','Provide data analysis, control expertise and evidence review'],
   ['An investigation led by internal audit','Permitted when the function is qualified, authorized and independent, under board oversight'],
   ['Reviewing investigation outcomes','Assess the adequacy of procedures and the controls recommended'],
   ['Fixing the control after the event','A design recommendation and follow-up']]},
 {'type':'h','t':'2) Interview techniques'},
 {'type':'ul','items':[
   'Plan: who is interviewed, in what order, and what evidence is ready before the question.',
   'Start with open questions (what happens in this process?) and move to closed questions for detail.',
   'Do not reveal everything you know at the start, to avoid reshaping the account.',
   'Separate the witness (has information) from the subject (may be involved).',
   'Listen more than you talk, and record facts rather than conclusions.',
   'Document the record, have it read and signed, and never threaten penalties.',
   'Involve legal counsel where a criminal or disciplinary path is possible.']},
 {'type':'h','t':'3) Investigation techniques and preserving evidence'},
 {'type':'p','t':'Evidence in fraud cases is fragile: a file can be deleted, an email removed, a system log altered. The first practical step is preservation: a copy of records, a signed receipt and handover log (chain of custody), and a record of who touched the evidence and when. Evidence whose custody cannot be shown loses its value in court or before a disciplinary panel.'},
 {'type':'table','title':'Evidence types and their weight',
  'head':['Type','Examples','Evidential weight'],
  'rows':[
   ['Original signed document','Purchase order, invoice, contract','High if custody is proven'],
   ['System log','Change log, login log, access log','High if the system is protected'],
   ['Digital evidence','Email, files, images','Medium to high depending on preservation'],
   ['Witness statement','Interview record','Medium, needs corroboration'],
   ['Data analysis','Patterns, duplication, anomalies','A strong indicator that needs documentary confirmation']]},
 {'type':'h','t':'4) Fraud testing methods'},
 {'type':'ul','items':[
   'Test the full population rather than a sample: every invoice, every supplier, every change.',
   'Duplication tests: repeated invoices, identical amounts on the same day.',
   'Related-party tests: matching addresses, accounts or phone numbers.',
   'Timing tests: transactions before close, at weekends or after hours.',
   'Surprise counts and visits to high-risk locations.',
   'Price comparisons against market or external sources.']},
 {'type':'h','t':'5) Coordination and learning from history'},
 {'type':'p','t':'Before designing fraud procedures, the auditor reviews the current fraud risk assessment, the results and trends of prior investigations, whistleblower reports and their analysis, and external audit and regulator observations. Recurring patterns in that history are the best guide to where testing should focus.'},
]

en_s3 = [
 {'type':'p','t':'Investigation questions usually ask for the first action. It is always to preserve and secure the evidence, not to confront or interrogate the suspect. Planning and analysis follow preservation, then interviews.'},
 {'type':'table','title':'Situation and first action',
  'head':['Situation','First action'],
  'rows':[
   ['An employee appears to be changing supplier records','Preserve copies of records and the change log before any wide notification'],
   ['A complaint against a senior manager','Preserve evidence and report to the audit committee or independent channel'],
   ['Interviewing a potentially involved employee','Plan and schedule the interview with the authorized party and legal'],
   ['A suspicious bank transfer is found','Stop similar payments and document the chain of custody'],
   ['A fraud report in a remote branch','Analyse the branch data before a surprise site visit']]},
 {'type':'p','t':'The common error is starting with the interview, letting the person alter records or coordinate with others. The correct order is preserve, analyse, plan, interview, document, report.'},
]

en_s4 = [
 {'type':'p','t':'A company’s data analysis showed that a procurement employee changed the bank details of three suppliers within six months, and one transfer reached SAR 480,000. The auditor wanted to interview the employee immediately, and the CFO asked to “handle it quietly before we tell the board”.'},
 {'type':'table','title':'Situation and action',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['Bank details changed for three suppliers','A strong indicator of diverted payments','Preserve the change logs and bank records first'],
   ['The CFO asks for calm','A delay attempt that may damage evidence','Document the request and report to the audit committee'],
   ['An immediate interview proposed','Allows records to be altered and coordination to occur','Delay the interview until preservation and analysis are complete'],
   ['A SAR 480,000 transfer','Financial exposure estimate','Trace the transfer and verify the three suppliers']]},
 {'type':'calc','title':'Timeline and cost',
  'lines':[
   ['Preservation and documentation','1 day'],
   ['Data and bank record analysis','3 days'],
   ['Verification of the three suppliers','2 days'],
   ['Interviews','2 days'],
   ['Reporting','1 day'],
   ['Total elapsed','9 working days'],
   ['Team hours (6 a day)','54 hours × SAR 340 = SAR 18,360'],
   ['Potential exposure','SAR 480,000']]},
 {'type':'p','t':'The post-event recommendation: fix the bank-detail change control (dual approval, independent notification to the supplier, a 24-hour delay before execution), review all similar changes across the company, and report to the board with the effect and the action.'},
 {'type':'note','t':'Notice the recommendation addresses the mechanism that allowed the change, not only the employee’s behaviour. That is the level of recommendation Part 1 questions reward.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Investigation is a management and legal responsibility; internal audit supports, or leads when qualified and authorized.',
   'First action: preserve evidence and the chain of custody.',
   'Interview: plan, open questions, separate witness from subject, document and sign.',
   'Testing: full population, duplication, related parties, timing.',
   'Use history: prior assessments, investigations, reports, external observations.',
   'The auditor does not decide punishment or confront without planning.']},
 {'type':'note','t':'Common mistakes: starting with the interview; notifying widely before preservation; accepting a “quiet handling” request from management that may be a party; and relying on a small sample instead of the full population.'},
]

en_s6 = [
 {'type':'p','t':'Fraud investigation is an ordered process: preserve evidence, analyse, plan, interview, document, report, then fix the control. The internal auditor’s role is defined but flexible: support, or lead when qualified, while preserving independence and leaving punishment to others.'},
 {'type':'ul','items':[
   'Preserve evidence before anything else.',
   'An interview gathers information; it does not prove the interviewer’s cleverness.',
   'Full-population analysis finds what samples miss.',
   'Institutional history shows where to test.',
   'The recommendation fixes the control that allowed the event.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What is the first action on suspicion?','Preserve evidence and the chain of custody'],
   ['Who leads the investigation?','The authorized party (management/legal); internal audit may lead when qualified and independent'],
   ['How is an interview run?','Planned, open questions, documented and signed, with legal present where needed'],
   ['What is the strongest testing approach?','Full-population analysis with duplication, relationship and timing tests'],
   ['What follows proof of the event?','Fix the control, assess the effect, report to the board']]},
]

en['mcq'] = [
 {'q':'What is the first action when an indicator of bank-detail tampering is found?',
  'opts':['Interview the employee immediately',
          'Preserve records and evidence with a chain of custody',
          'Inform all management',
          'Notify the regulator'],
  'a':1,
  'why':'Evidence is fragile and can be altered or deleted. Preservation and documentation come first, then analysis, planning and interview.'},
 {'q':'Which statement correctly describes internal audit’s role in an investigation?',
  'opts':['It always leads every investigation',
          'It supports with expertise and may lead when qualified and authorized while preserving independence',
          'It decides disciplinary penalties',
          'It avoids any involvement'],
  'a':1,
  'why':'The role is flexible and defined: support or lead under conditions, without deciding punishment and without avoiding professional responsibility.'},
 {'q':'Which interview approach is best at the start?',
  'opts':['Direct accusatory questions',
          'Open questions to understand the process, then closed questions for detail',
          'Revealing all evidence at once',
          'Requesting a written confession'],
  'a':1,
  'why':'Open questions build understanding and expose inconsistencies, then closed questions pin down detail. Accusation and full disclosure weaken the interview.'},
 {'q':'What does chain of custody mean?',
  'opts':['The order of interviews',
          'Documenting who obtained the evidence, when, and how it passed between hands',
          'The order of files in the system',
          'Backup procedures'],
  'a':1,
  'why':'Chain of custody records the evidence’s path and prevents challenges to its integrity. Without it, evidence loses value in court or before a disciplinary panel.'},
 {'q':'Which test best exposes shell suppliers?',
  'opts':['A sample of 25 invoices',
          'Analysing all suppliers for matching addresses, accounts or phone numbers',
          'Interviewing the procurement manager',
          'Reading the procurement policy'],
  'a':1,
  'why':'A shell supplier is exposed by full-population relationship and matching analysis, not by a small sample, an interview or a policy.'},
 {'q':'The CFO asks to “handle it quietly before we tell the board”. What is the right response?',
  'opts':['Agree to avoid embarrassment',
          'Document the request and report to the audit committee',
          'Delay the investigation for a month',
          'Close the file if the amount is small'],
  'a':1,
  'why':'Delaying reporting of a fraud event threatens integrity, especially when management may be a party. Documenting and reporting to the board is the correct path.'},
 {'q':'What is the main value of reviewing prior investigation results and trends?',
  'opts':['Making the report longer',
          'Identifying where testing and control fixes should focus',
          'Proving management competence',
          'Reducing headcount'],
  'a':1,
  'why':'History reveals patterns and recurring areas, directing testing and resources to the highest actual risk.'},
 {'q':'After a suspicious transfer is proven, what is the most appropriate recommendation?',
  'opts':['Punish the employee only',
          'Fix the bank-detail change control with dual approval, independent notification and a delay, and review all similar changes',
          'Add procurement staff',
          'Issue a circular on honesty'],
  'a':1,
  'why':'An effective recommendation closes the mechanism that allowed the change and examines the full population of similar changes, not just the individual.'},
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

d = {'slug':'c1-11','crumb_ar':'الجزء الأول · القسم د · الموضوع ١١','crumb_en':'Part 1 · Section D · Topic 11',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-11.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
