# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'حوكمة المنشأة وثقافة الرقابة والامتثال'
ar['sub'] = ('الجزء الأول · القسم ج (الحوكمة وإدارة المخاطر والرقابة) — مفهوم الحوكمة وأدوار المجلس والإدارة '
             'ووظيفة المراجعة ومقدمي التأكيد الآخرين، أطر الحوكمة ومبادئها، أثر الثقافة وبيئة الرقابة، '
             'والالتزامات الأخلاقية والقانونية ودور المراجع الداخلي في الإطار الأخلاقي.')

ar['tree'] = [
 {'t': 'مفهوم الحوكمة', 'kids': [
   'توجيه المنشأة والرقابة عليها',
   'توزيع الحقوق والمسؤوليات بين الأطراف',
   'قواعد اتخاذ القرار والمساءلة',
   'العلاقة بين المجلس والإدارة وأصحاب المصلحة']},
 {'t': 'الأطراف والأدوار', 'kids': [
   'المجلس ولجانه: التوجيه والإشراف والمساءلة',
   'الإدارة العليا: التنفيذ وإدارة المخاطر',
   'المراجعة الداخلية: تأكيد مستقل (الخط الثالث)',
   'المدقق الخارجي والجهات التنظيمية: تأكيد خارجي',
   'لجنة المراجعة: إشراف على التأكيد والرقابة المالية']},
 {'t': 'أطر ومبادئ الحوكمة', 'kids': [
   'مبادئ: المساءلة، الشفافية، العدالة، المسؤولية',
   'أطر: مبادئ منظمة التعاون الاقتصادي، كود الحوكمة السعودي، كينج، COSO',
   'الفرق بين الإطار والمبدأ']},
 {'t': 'الثقافة وبيئة الرقابة', 'kids': [
   'نبرة القيادة من الأعلى',
   'السلوكيات الفعلية مقابل القيم المكتوبة',
   'أثر قرارات الإدارة على المخاطر',
   'مؤشرات الثقافة: الشكاوى، دوران الموظفين، نتائج الاستبيانات']},
 {'t': 'الامتثال والإطار الأخلاقي', 'kids': [
   'المتطلبات القانونية والتنظيمية',
   'مدونة السلوك وسياسات الأخلاق',
   'قنوات الإبلاغ (المخبرين)',
   'دور المراجع الداخلي: تقييم لا إدارة']},
]

s1 = [
 {'type':'p','t':'الحوكمة هي الطريقة التي تُوجَّه بها المنشأة وتُراقَب بها: من يقرر، ومن يشرف، ومن يُساءل، وكيف تُوازن مصالح المجلس والإدارة وأصحاب المصلحة. المراجعة الداخلية ليست طرفًا محايدًا في هذه الخريطة؛ هي الخط الثالث الذي يعطي المجلس تأكيدًا مستقلًا أن بقية الخطوط تعمل.'},
 {'type':'p','t':'الثقافة هي الجزء غير المكتوب من الحوكمة: ما يحدث فعلًا حين يتعارض الربح مع الالتزام. المنشأة قد تملك مدونة سلوك ممتازة وتشجع في الوقت نفسه على «إنجاز الأرقام بأي طريقة». المراجع الداخلي يقيس الثقافة بما يحدث لا بما يُكتب: هل تُبلغ المخاوف؟ هل تُعاقب من يبلغ؟ هل يُسأل المسؤولون عن نتائجهم الأخلاقية؟'},
 {'type':'note','t':'قاعدة: كل سؤال حوكمة يعود إلى ثلاثة أسئلة — من يملك السلطة؟ من يشرف؟ من يقدم التأكيد؟ والجواب الصحيح دائمًا يحفظ استقلال من يقدم التأكيد.'},
]

s2 = [
 {'type':'h','t':'١) مفهوم الحوكمة وأطرافها'},
 {'type':'p','t':'الحوكمة مجموعة الترتيبات التي تحدد توزيع الحقوق والمسؤوليات بين المجلس والإدارة وأصحاب المصلحة، وقواعد اتخاذ القرار، ومسار المساءلة. مبادئها الأربعة التي تتكرر في الأسئلة: المساءلة (من يحاسب من)، والشفافية (ما يُفصح عنه)، والعدالة (معاملة الأطراف)، والمسؤولية (الالتزام تجاه المجتمع والبيئة).'},
 {'type':'table','title':'من يفعل ماذا في الحوكمة',
  'head':['الطرف','الدور','ما لا يفعله'],
  'rows':[
   ['المجلس','توجيه الاستراتيجية، الإشراف على الإدارة، اعتماد الميثاق والخطة، استلام التأكيد','إدارة التشغيل اليومي'],
   ['لجنة المراجعة','الإشراف على التقارير المالية والمراجعة الداخلية والخارجية والرقابة','اتخاذ قرارات تنفيذية'],
   ['الإدارة العليا','تنفيذ الاستراتيجية وإدارة المخاطر وتشغيل الضوابط','تقييم فعالية ضوابطها باستقلال'],
   ['المراجعة الداخلية','تأكيد مستقل وموضوعي (الخط الثالث)','تشغيل ضوابط أو إدارة مخاطر'],
   ['المدقق الخارجي','رأي مستقل في القوائم المالية','تقديم خدمات إدارة مخاطر للعميل'],
   ['الجهة التنظيمية','وضع المتطلبات والرقابة القطاعية','إدارة المنشأة']]},
 {'type':'h','t':'٢) أطر الحوكمة ومبادئها'},
 {'type':'p','t':'الإطار مجموعة مبادئ وترتيبات مقبولة على نطاق واسع (مثل مبادئ حوكمة الشركات لمنظمة التعاون الاقتصادي والتنمية، أو أدلة الحوكمة الوطنية، أو كود كينج، أو إطار COSO للحوكمة والرقابة). المبدأ قاعدة عامة، والإطار يجمع المبادئ ويشرح كيف تُطبَّق. الامتحان يسأل عادةً: «أي إطار يساعد المنشأة على تقييم حوكمتها؟» والجواب: أي إطار معترف به يُطبَّق بانتظام ويُقاس به الوضع الفعلي.'},
 {'type':'h','t':'٣) الثقافة وبيئة الرقابة'},
 {'type':'ul','items':[
   'نبرة القيادة من الأعلى: ما يقوله ويعمل به كبار المسؤولين.',
   'السلوكيات الفعلية: كيف يُكافأ الأداء، وهل يُعاقب من يخالف القيم.',
   'قنوات الإبلاغ: هل يبلغ الموظفون عن المخاوف بلا خوف؟',
   'الشفافية في الأخطاء: هل تُعالج أم تُخفى؟',
   'مؤشرات قابلة للقياس: عدد البلاغات، دوران الموظفين، نتائج استبيانات الثقافة، معدل انتهاكات السياسة.']},
 {'type':'h','t':'٤) الامتثال والإطار الأخلاقي'},
 {'type':'p','t':'الامتثال يعني الالتزام بالقوانين واللوائح والسياسات. المنشأة تبني إطارًا أخلاقيًا: مدونة سلوك، سياسات تضارب المصالح والهدايا، تدريب إلزامي، قناة إبلاغ مستقلة، ولجنة أخلاقيات. دور المراجع الداخلي: تقييم تصميم هذا الإطار وفعاليته، لا إدارته ولا التحقيق في كل بلاغ بدلًا عن الإدارة.'},
 {'type':'table','title':'دور المراجع الداخلي في الإطار الأخلاقي',
  'head':['النشاط','هل يقوم به المراجع الداخلي؟','التفصيل'],
  'rows':[
   ['تقييم فعالية مدونة السلوك','نعم','ضمن مهمة حوكمة أو امتثال'],
   ['إدارة قناة الإبلاغ','لا','تدار من الامتثال أو مكتب مستقل'],
   ['التحقيق في كل بلاغ','لا','التحقيق مسؤولية إدارة، والمراجع يقيّم العملية'],
   ['مراجعة نتائج التحقيقات','نعم','للتأكد من الاكتمال والاتساق'],
   ['تدريب الموظفين على السلوك','استشارة فقط','مع عدم الشهادة لاحقًا على ما دُرّب عليه']]},
]

s3 = [
 {'type':'p','t':'أسئلة الحوكمة تُقاس غالبًا بخريطة التأكيد: من يعطي تأكيدًا عن ماذا، وأين يوجد تداخل أو فراغ. المراجع الداخلي الجيد يبني خريطة التأكيد قبل الخطة، لأنها تكشف الفراغات (مخاطر بلا تأكيد) والازدواج (مخاطرة يُؤكَّد عنها ثلاث مرات بلا داعٍ).'},
 {'type':'table','title':'مثال خريطة تأكيد',
  'head':['الموضوع','الخط الأول','الخط الثاني','تأكيد داخلي/خارجي'],
  'rows':[
   ['التقارير المالية','الإدارة المالية','الرقابة المالية','مراجعة داخلية + مدقق خارجي'],
   ['أمن المعلومات','تقنية المعلومات','إدارة المخاطر','مراجعة داخلية (أمن معلومات)'],
   ['الامتثال النظامي','الإدارات التشغيلية','الامتثال','مراجعة داخلية + جهة تنظيمية'],
   ['السلامة المهنية','العمليات','الصحة والسلامة','مراجعة داخلية + تدقيق خارجي'],
   ['الاستدامة والتقارير غير المالية','الاستدامة','إدارة المخاطر','تأكيد خارجي غالبًا']]},
 {'type':'p','t':'الثقافة تُقاس بمؤشرات لا بانطباعات. مثال عملي: نسبة البلاغات المغلقة خلال ٣٠ يومًا، ونسبة البلاغات التي أدت إلى إجراء، ومعدل دوران الموظفين في الإدارات عالية المخاطر، ونتائج استبيان السلوك. الأرقام تحوّل «الثقافة سيئة» إلى نتيجة قابلة للنقاش.'},
]

s4 = [
 {'type':'p','t':'شركة مقاولات: مجلس من ٧ أعضاء، منهم ٢ مستقلان، ولجنة مراجعة تجتمع مرتين سنويًا. مدير الامتثال يرفع تقاريره إلى المدير المالي، وقناة الإبلاغ تمر عبر المدير المالي أيضًا. أُغلقت ٤٨ بلاغًا من ٦٢ خلال الشهر الماضي، ولم يُتخذ إجراء في أي منها. مراجعة داخلية من ٥ مراجعين تغطي ٣٠٪ من المخاطر العالية.'},
 {'type':'table','title':'الوضع والتحليل والقرار',
  'head':['الوضع','التحليل','القرار'],
  'rows':[
   ['٢ من ٧ أعضاء مستقلون','تمثيل ضعيف للاستقلالية في المجلس','توصية بزيادة الأعضاء المستقلين'],
   ['مدير الامتثال يرفع للمدير المالي','وظيفة خط ثانٍ تحت من تراقبه','توصية بتقرير وظيفي للمجلس أو لجنة المراجعة'],
   ['قناة إبلاغ تمر بالمدير المالي','تعارض مباشر مع هدف حماية المبلغين','قناة مستقلة ولجنة إشراف'],
   ['٤٨ بلاغًا مغلقًا بلا إجراء','مؤشر ثقافة سلبية','اختبار جودة معالجة البلاغات'],
   ['تغطية ٣٠٪ من المخاطر العالية','فجوة تأكيد كبيرة','إعادة ترتيب الخطة وإبلاغ المجلس']]},
 {'type':'calc','title':'فجوة التأكيد بالأرقام',
  'lines':[
   ['عدد المخاطر العالية في سجل المخاطر','٤٠ مخاطرة'],
   ['ما غطته المراجعة الداخلية هذا العام','١٢ مخاطرة'],
   ['نسبة التغطية','٣٠٪'],
   ['متوسط ساعات المهمة للمخاطرة العالية','١٦٠ ساعة'],
   ['الساعات اللازمة لتغطية الـ٤٠','٦٬٤٠٠ ساعة'],
   ['الساعات المتاحة للمراجعة الداخلية','٥٬٠٨٦ ساعة'],
   ['الفجوة السنوية','١٬٣١٤ ساعة (٨ مهام)'],
   ['الخيار','توسيع الفريق أو الاعتماد على مقدم خدمة خارجي أو قبول رسمي للفجوة']]},
 {'type':'note','t':'لاحظ أن الإجابة لا تطالب المراجع بإصلاح الحوكمة؛ بل بتقييمها ورفع النتيجة للمجلس مع أثر كمي. الإصلاح قرار المجلس والإدارة.'},
]

s5 = [
 {'type':'ul','items':[
   'الحوكمة: توجيه ورقابة ومساءلة، ومبادئها المساءلة والشفافية والعدالة والمسؤولية.',
   'الأدوار: المجلس يشرف، الإدارة تنفذ، المراجعة تؤكد، المدقق الخارجي يعطي رأيًا، الجهة التنظيمية تفرض.',
   'لجنة المراجعة تشرف على التأكيد والرقابة المالية ولا تدير.',
   'الثقافة تُقاس بمؤشرات: بلاغات، دوران، استبيانات، انتهاكات.',
   'الإطار الأخلاقي: مدونة، سياسات، تدريب، قناة إبلاغ، لجنة أخلاقيات.',
   'المراجع يقيّم الإطار الأخلاقي ولا يديره.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار وجود مدونة سلوك دليلًا على ثقافة جيدة؛ إدارة المراجعة الداخلية لقناة البلاغات؛ الخلط بين لجنة المراجعة ولجنة المخاطر؛ وتغطية الفراغ في التأكيد بلا إبلاغ المجلس.'},
]

s6 = [
 {'type':'p','t':'الحوكمة ترتيب للسلطة والمساءلة، والثقافة سلوك فعلي، والامتثال إطار أخلاقي وقانوني. المراجعة الداخلية تقيّم الثلاثة وتقدم تأكيدًا مستقلًا عنها، وتستخدم خريطة التأكيد لكشف الفراغات والازدواج، وتحوّل نتائجها إلى أرقام يفهمها المجلس.'},
 {'type':'ul','items':[
   'مبادئ الحوكمة الأربعة تُحفظ وتُطبَّق.',
   'خريطة التأكيد أداة المراجع لكشف الفراغات.',
   'الثقافة تُقاس بمؤشرات لا بانطباعات.',
   'المراجع لا يدير قناة الإبلاغ ولا يحقق بدل الإدارة.',
   'فجوة التأكيد تُقاس بالساعات وتُرفع للمجلس.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['من يشرف على التأكيد والرقابة المالية؟','لجنة المراجعة'],
   ['هل يدير المراجع قناة البلاغات؟','لا؛ يقيّم فعاليتها ويراجع نتائج التحقيقات'],
   ['كيف تُقاس الثقافة؟','مؤشرات قابلة للقياس لا انطباعات'],
   ['ماذا لو وجدت فجوة تأكيد؟','تُقاس بالساعات وتُرفع للمجلس'],
   ['هل وجود مدونة سلوك يكفي؟','لا؛ الفعالية تُقاس بالتطبيق والنتائج']]},
]

ar['mcq'] = [
 {'q':'أي وصف يعبّر عن مفهوم الحوكمة؟',
  'opts':['إدارة العمليات اليومية بكفاءة',
          'ترتيبات توجيه المنشأة والرقابة عليها وتوزيع المسؤوليات والمساءلة',
          'إعداد القوائم المالية وفق المعايير',
          'الرقابة على الموظفين المخالفين'],
  'a':1,
  'why':'الحوكمة ترتيبات التوجيه والرقابة والمساءلة بين المجلس والإدارة وأصحاب المصلحة، وليست إدارة يومية ولا إعداد قوائم.'},
 {'q':'أي مبدأ من مبادئ الحوكمة يعني الإفصاح الواضح عن القرارات والنتائج؟',
  'opts':['المساءلة','الشفافية','العدالة','المسؤولية'],
  'a':1,
  'why':'الشفافية تعني الإفصاح عن المعلومات والقرارات والنتائج. المساءلة عن المحاسبة على النتائج، والعدالة معاملة الأطراف، والمسؤولية الالتزام تجاه المجتمع.'},
 {'q':'مدير الامتثال يرفع تقاريره إلى المدير المالي، وقناة الإبلاغ تمر عبره. ما التقييم الأنسب؟',
  'opts':['ترتيب مقبول لأنه إداري',
          'ضعف في الحوكمة: وظيفة رقابية تحت من تراقبه وقناة إبلاغ غير مستقلة',
          'لا مشكلة لأن الامتثال وظيفة خط ثانٍ',
          'يُترك القرار للإدارة'],
  'a':1,
  'why':'وظيفة الخط الثاني تحت المدير المالي تفقد استقلالها الفعلي، وقناة إبلاغ تمر بمن قد يكون طرفًا في البلاغ تُضعف الثقة. المعالجة: تقرير وظيفي للمجلس وقناة مستقلة.'},
 {'q':'ما دور المراجع الداخلي تجاه الإطار الأخلاقي للمنشأة؟',
  'opts':['إدارة مدونة السلوك',
          'تقييم تصميم الإطار وفعاليته',
          'التحقيق في كل بلاغ بدلًا عن الإدارة',
          'معاقبة المخالفين'],
  'a':1,
  'why':'الدور تقييمي: هل الإطار مصمم جيدًا وهل يعمل؟ الإدارة والتحقيق والعقاب مسؤوليات تنفيذية.'},
 {'q':'أي مؤشر يقيس الثقافة بشكل أفضل؟',
  'opts':['عدد صفحات مدونة السلوك',
          'نسبة البلاغات التي أدت إلى إجراء ومعدل دوران الموظفين في الإدارات عالية المخاطر',
          'عدد اجتماعات المجلس',
          'قيمة المكافآت السنوية'],
  'a':1,
  'why':'الثقافة تُقاس بالسلوك والنتائج: معالجة البلاغات ودوران الموظفين والانتهاكات، لا بعدد الصفحات أو الاجتماعات.'},
 {'q':'ما فائدة خريطة التأكيد في الحوكمة؟',
  'opts':['تحديد ميزانية المراجعة',
          'كشف فراغات التأكيد والازدواج بين مقدمي التأكيد',
          'استبدال خطة المراجعة',
          'قياس أداء الإدارة'],
  'a':1,
  'why':'خريطة التأكيد تحدد من يؤكد ماذا، فتكشف المخاطر بلا تأكيد والتأكيد المتكرر الذي يهدر الموارد.'},
 {'q':'عند وجود فجوة كبيرة في تغطية المخاطر العالية، ما التصرف الصحيح؟',
  'opts':['تجاهلها لأن الموارد محدودة',
          'قياسها بالساعات ورفعها للمجلس مع خيارات المعالجة',
          'تقليص النطاق بصمت',
          'تحويلها إلى المدقق الخارجي'],
  'a':1,
  'why':'الفجوة تُقاس وتُرفع للجهة التي تملك القرار (المجلس) مع خيارات: موارد إضافية أو خدمات خارجية أو قبول رسمي.'},
 {'q':'أي عبارة تصف دور لجنة المراجعة تصفًا صحيحًا؟',
  'opts':['تدير المراجعة الداخلية يوميًا',
          'تشرف على التقارير المالية والمراجعة الداخلية والخارجية والرقابة',
          'تعتمد القوائم المالية بدلًا عن المجلس',
          'تنفذ خطط التصحيح'],
  'a':1,
  'why':'لجنة المراجعة لجنة إشراف: تشرف على عملية التقارير المالية والمراجعة والرقابة، ولا تدير الوظيفة يوميًا ولا تنفذ التصحيح.'},
]

en = {}
en['title'] = 'Organizational governance, culture and compliance'
en['sub'] = ('Part 1 · Section C (Governance, Risk Management, and Control) — the concept of governance and the roles of '
             'the board, management, internal audit and other assurance providers, governance frameworks and principles, '
             'the effect of culture on the control environment, and ethical and compliance obligations.')

en['tree'] = [
 {'t': 'The concept of governance', 'kids': [
   'Directing and controlling the organization',
   'Allocating rights and responsibilities',
   'Decision rules and accountability',
   'The board, management and stakeholder relationship']},
 {'t': 'Parties and roles', 'kids': [
   'Board and committees: direction, oversight, accountability',
   'Senior management: execution and risk management',
   'Internal audit: independent assurance (third line)',
   'External auditor and regulators: external assurance',
   'Audit committee: oversight of assurance and financial control']},
 {'t': 'Frameworks and principles', 'kids': [
   'Principles: accountability, transparency, fairness, responsibility',
   'Frameworks: OECD principles, national codes, King, COSO',
   'Framework versus principle']},
 {'t': 'Culture and the control environment', 'kids': [
   'Tone at the top',
   'Actual behaviour versus written values',
   'How management decisions shape risk',
   'Indicators: complaints, turnover, survey results']},
 {'t': 'Compliance and the ethical framework', 'kids': [
   'Legal and regulatory requirements',
   'Codes of conduct and ethics policies',
   'Whistleblowing channels',
   'The auditor’s role: assess, do not manage']},
]

en_s1 = [
 {'type':'p','t':'Governance is how an organization is directed and controlled: who decides, who oversees, who is held to account, and how the interests of the board, management and stakeholders are balanced. Internal audit is not a neutral bystander in that map; it is the third line that gives the board independent assurance that the other lines work.'},
 {'type':'p','t':'Culture is the unwritten part of governance: what actually happens when profit conflicts with compliance. An organization can own an excellent code of conduct and simultaneously push people to “hit the numbers anyway”. Internal audit measures culture by what happens rather than what is written: are concerns raised, is the person who raises them punished, and are managers held accountable for ethical outcomes?'},
 {'type':'note','t':'Rule: every governance question reduces to three: who holds authority, who oversees, and who provides assurance? The right answer always protects the independence of the assurer.'},
]

en_s2 = [
 {'type':'h','t':'1) The concept of governance and its parties'},
 {'type':'p','t':'Governance is the set of arrangements that allocate rights and responsibilities among the board, management and stakeholders, set decision rules, and define accountability. Four principles recur in questions: accountability (who answers to whom), transparency (what is disclosed), fairness (how parties are treated) and responsibility (duty to society and the environment).'},
 {'type':'table','title':'Who does what in governance',
  'head':['Party','Role','What it does not do'],
  'rows':[
   ['Board','Sets strategy direction, oversees management, approves the charter and plan, receives assurance','Run daily operations'],
   ['Audit committee','Oversees financial reporting, internal and external audit and control','Take executive decisions'],
   ['Senior management','Executes strategy, manages risk, operates controls','Independently assess its own controls'],
   ['Internal audit','Independent, objective assurance (third line)','Operate controls or manage risk'],
   ['External auditor','Independent opinion on the financial statements','Provide risk management services to the client'],
   ['Regulator','Sets requirements and supervises the sector','Manage the organization']]},
 {'type':'h','t':'2) Governance frameworks and principles'},
 {'type':'p','t':'A framework is a widely accepted set of principles and arrangements (for example the OECD corporate governance principles, national governance codes, King IV, or the COSO framework). A principle is a general rule; a framework gathers principles and explains how they are applied. The exam typically asks which framework helps an organization assess its governance; the answer is any recognised framework applied consistently and measured against actual practice.'},
 {'type':'h','t':'3) Culture and the control environment'},
 {'type':'ul','items':[
   'Tone at the top: what senior leaders say and do.',
   'Actual behaviour: how performance is rewarded and whether breaches of values are punished.',
   'Reporting channels: do people raise concerns without fear?',
   'Transparency about errors: are they addressed or hidden?',
   'Measurable indicators: number of reports, staff turnover, culture survey results, policy breach rates.']},
 {'type':'h','t':'4) Compliance and the ethical framework'},
 {'type':'p','t':'Compliance means adherence to laws, regulations and policies. Organizations build an ethical framework: a code of conduct, conflict-of-interest and gifts policies, mandatory training, an independent reporting channel and an ethics committee. The internal auditor’s role is to assess the design and effectiveness of that framework, not to manage it or investigate every report in place of management.'},
 {'type':'table','title':'The auditor’s role in the ethical framework',
  'head':['Activity','Does internal audit do it?','Detail'],
  'rows':[
   ['Assess the effectiveness of the code of conduct','Yes','Within a governance or compliance engagement'],
   ['Run the whistleblowing channel','No','Run by compliance or an independent office'],
   ['Investigate every report','No','Investigation is management’s job; audit assesses the process'],
   ['Review investigation outcomes','Yes','To confirm completeness and consistency'],
   ['Deliver conduct training','Advisory only','Without later attesting to what was taught']]},
]

en_s3 = [
 {'type':'p','t':'Governance questions are often answered with an assurance map: who gives assurance over what, and where duplication or gaps sit. A good auditor builds the map before the plan, because it reveals gaps (risk with no assurance) and duplication (a risk assured three times for no reason).'},
 {'type':'table','title':'An example assurance map',
  'head':['Area','First line','Second line','Internal or external assurance'],
  'rows':[
   ['Financial reporting','Finance','Financial control','Internal audit + external audit'],
   ['Information security','IT','Risk management','Internal audit (IT security)'],
   ['Regulatory compliance','Business units','Compliance','Internal audit + regulator'],
   ['Health and safety','Operations','HSE','Internal audit + external inspection'],
   ['Sustainability reporting','Sustainability','Risk management','Usually external assurance']]},
 {'type':'p','t':'Culture is measured with indicators, not impressions: the percentage of reports closed within 30 days, the percentage leading to action, turnover in high-risk units, and conduct survey results. Numbers turn “the culture is poor” into a finding that can be discussed.'},
]

en_s4 = [
 {'type':'p','t':'A contracting company: a seven-member board with two independents, and an audit committee that meets twice a year. The compliance manager reports to the CFO, and the whistleblowing channel also runs through the CFO. Of 62 reports, 48 were closed last month with no action taken, and a five-person internal audit team covers 30% of high risks.'},
 {'type':'table','title':'Situation, analysis, decision',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['Two of seven directors are independent','Weak independence on the board','Recommend more independent members'],
   ['Compliance reports to the CFO','A second-line function under the party it monitors','Recommend a functional line to the board or audit committee'],
   ['Whistleblowing through the CFO','A direct conflict with protecting reporters','An independent channel with oversight'],
   ['48 reports closed with no action','A negative culture indicator','Test the quality of report handling'],
   ['30% coverage of high risks','A significant assurance gap','Re-prioritise the plan and report to the board']]},
 {'type':'calc','title':'The assurance gap in numbers',
  'lines':[
   ['High risks on the risk register','40 risks'],
   ['Covered by internal audit this year','12 risks'],
   ['Coverage','30%'],
   ['Average engagement hours per high risk','160 hours'],
   ['Hours needed to cover all 40','6,400 hours'],
   ['Hours available to internal audit','5,086 hours'],
   ['Annual gap','1,314 hours (8 engagements)'],
   ['Options','Expand the team, use an external provider, or formally accept the gap']]},
 {'type':'note','t':'Note that the answer does not ask the auditor to fix governance; it asks for assessment and a quantified escalation. Fixing is the board’s and management’s decision.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Governance: direction, control and accountability, with the principles of accountability, transparency, fairness and responsibility.',
   'Roles: the board oversees, management executes, internal audit assures, the external auditor opines, the regulator requires.',
   'The audit committee oversees assurance and financial control; it does not manage.',
   'Culture is measured by indicators: reports, turnover, surveys, breaches.',
   'The ethical framework: code, policies, training, reporting channel, ethics committee.',
   'The auditor assesses the ethical framework; it does not run it.']},
 {'type':'note','t':'Common mistakes: treating the existence of a code of conduct as evidence of good culture; letting internal audit run the whistleblowing channel; confusing the audit committee with the risk committee; and covering an assurance gap without telling the board.'},
]

en_s6 = [
 {'type':'p','t':'Governance is the arrangement of authority and accountability, culture is actual behaviour, and compliance is a legal and ethical framework. Internal audit assesses all three and gives independent assurance, using an assurance map to find gaps and duplication, and turning results into numbers the board can act on.'},
 {'type':'ul','items':[
   'The four governance principles are memorised and applied.',
   'The assurance map is the auditor’s tool for finding gaps.',
   'Culture is measured by indicators, not impressions.',
   'The auditor does not run the reporting channel or investigate in management’s place.',
   'An assurance gap is measured in hours and escalated to the board.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Who oversees assurance and financial control?','The audit committee'],
   ['Does internal audit run the whistleblowing channel?','No; it assesses effectiveness and reviews investigation outcomes'],
   ['How is culture measured?','With measurable indicators, not impressions'],
   ['What if an assurance gap exists?','Quantify it in hours and report it to the board'],
   ['Is a code of conduct sufficient?','No; effectiveness is measured by application and outcomes']]},
]

en['mcq'] = [
 {'q':'Which description reflects the concept of governance?',
  'opts':['Managing daily operations efficiently',
          'Arrangements for directing and controlling the organization and allocating responsibility and accountability',
          'Preparing financial statements to accounting standards',
          'Disciplining non-compliant employees'],
  'a':1,
  'why':'Governance is about direction, control and accountability between the board, management and stakeholders; it is not daily management or financial reporting.'},
 {'q':'Which governance principle means clear disclosure of decisions and results?',
  'opts':['Accountability','Transparency','Fairness','Responsibility'],
  'a':1,
  'why':'Transparency is disclosure of information, decisions and results. Accountability is answering for outcomes, fairness is treatment of parties, responsibility is duty to society.'},
 {'q':'The compliance manager reports to the CFO and the whistleblowing channel runs through the CFO. What is the best assessment?',
  'opts':['Acceptable because it is administrative',
          'A governance weakness: a control function under the party it monitors, with a non-independent reporting channel',
          'No issue because compliance is a second-line function',
          'The decision belongs to management'],
  'a':1,
  'why':'A second-line function under the CFO loses practical independence, and a channel routed through a potentially implicated executive undermines confidence. The fix is a functional line to the board and an independent channel.'},
 {'q':'What is the internal auditor’s role regarding the ethical framework?',
  'opts':['Managing the code of conduct',
          'Assessing the design and effectiveness of the framework',
          'Investigating every report instead of management',
          'Disciplining offenders'],
  'a':1,
  'why':'The role is assessment: is the framework designed well and is it working? Management, investigation and discipline are executive responsibilities.'},
 {'q':'Which indicator best measures culture?',
  'opts':['The number of pages in the code of conduct',
          'The percentage of reports leading to action and turnover in high-risk units',
          'The number of board meetings',
          'The value of annual bonuses'],
  'a':1,
  'why':'Culture is measured through behaviour and outcomes such as how reports are handled and staff turnover, not page counts or meeting frequency.'},
 {'q':'What is the value of an assurance map?',
  'opts':['Setting the audit budget',
          'Revealing assurance gaps and duplication among providers',
          'Replacing the audit plan',
          'Measuring management performance'],
  'a':1,
  'why':'The map shows who assures what, exposing risks with no assurance and repeated assurance that wastes resources.'},
 {'q':'When there is a large gap in high-risk coverage, what is the right response?',
  'opts':['Ignore it because resources are limited',
          'Quantify it in hours and present it to the board with options',
          'Quietly reduce scope',
          'Hand it to the external auditor'],
  'a':1,
  'why':'The gap is quantified and escalated to the body that owns the decision, with options: more resources, external provision, or formal acceptance.'},
 {'q':'Which statement correctly describes the audit committee?',
  'opts':['It manages internal audit day to day',
          'It oversees financial reporting, internal and external audit and control',
          'It approves the financial statements instead of the board',
          'It implements corrective action plans'],
  'a':1,
  'why':'The audit committee is an oversight committee covering financial reporting, audit and control; it does not manage the function or execute remediation.'},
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

d = {'slug':'c1-06','crumb_ar':'الجزء الأول · القسم ج · الموضوع ٦','crumb_en':'Part 1 · Section C · Topic 6',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-06.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
