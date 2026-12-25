# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'الاستقلالية والموضوعية ونموذج الخطوط الثلاثة'
ar['sub'] = ('الجزء الأول · القسم أ (طبيعة المراجعة الداخلية) — حالات ضعف الاستقلالية، مسؤولية المجلس '
             'والمدير التنفيذي في حمايتها، قيود الميزانية والنطاق، ونموذج الخطوط الثلاثة '
             'وكيف يمنع انتقال المراجعة الداخلية إلى الخط الأول أو الثاني.')

ar['tree'] = [
 {'t': 'الاستقلالية (تنظيمية)', 'kids': [
   'موقع الوظيفة وخط التقرير الوظيفي',
   'المعيار 7.1: تقرير وظيفي إلى المجلس',
   'حماية المجلس للوظيفة (8.1)',
   'موارد كافية (8.2)']},
 {'t': 'الموضوعية (فردية)', 'kids': [
   'المعيار 2.1: لا خضوع للرأي أو المصالح',
   '2.2: حماية الموضوعية (مراجعة ذاتية، معارف شخصية، تضارب مصالح)',
   '2.3: الإفصاح عن أي ضعف في الموضوعية',
   'الهدايا والمجاملات']},
 {'t': 'حالات ضعف الاستقلالية', 'kids': [
   'خط تقرير وظيفي غير مناسب (مالي أو تشغيلي)',
   'ميزانية يقرّها من يخضع للمراجعة',
   'قيود على النطاق أو الوصول',
   'ضغط لإخفاء نتائج أو تعديلها',
   'عمل تنفيذي داخل الخط الأول أو الثاني']},
 {'t': 'نموذج الخطوط الثلاثة', 'kids': [
   'الخط الأول: الإدارة التشغيلية تملك المخاطر وتدير الضوابط',
   'الخط الثاني: وظائف المخاطر والامتثال والجودة تقدّم خبرة ورقابة',
   'الخط الثالث: المراجعة الداخلية تأكيد مستقل وموضوعي',
   'الخطوط ليست هرمًا ولا تفصل مسؤولية الإدارة']},
 {'t': 'الضمانات عند تهديد الاستقلالية أو الموضوعية', 'kids': [
   'نقل المهمة إلى مراجع آخر أو فريق خارجي',
   'إشراف خارجي على المهمة',
   'الإفصاح للمجلس قبل البدء',
   'تدوير المراجعين وتحديد مدة الدور']},
]

s1 = [
 {'type':'p','t':'الاستقلالية والموضوعية ليستا شعارًا في الميثاق، بل حالتان تُقاسان بمواقف محددة: من يوافق على ميزانية المراجعة؟ إلى من يتقرر المدير التنفيذي للمراجعة؟ ماذا يحدث حين يطلب مدير تنفيذي حذف ملاحظة من تقرير؟ وماذا لو راجع المراجع نظامًا صمّمه هو قبل سنتين؟'},
 {'type':'p','t':'الاستقلالية مسألة موقع: الوظيفة يجب أن تكون خارج خط الإدارة التنفيذية التي تراجعها. الموضوعية مسألة شخص: كل مراجع يجب أن يصدر أحكامه بلا خضوع لرأي غيره أو لمصلحة تخصه. الوظيفة قد تكون مستقلة تنظيميًا وفيها مراجع غير موضوعي، وهذا لا يقل خطورة عن العكس.'},
 {'type':'note','t':'قاعدة الامتحان: أي سؤال يذكر أن المراجع «صمّم» أو «نفّذ» أو «أدار» شيئًا ثم طُلب منه تقييمه، فالجواب تضارب أدوار (مراجعة ذاتية)، والحل ضمانة لا مجاملة.'},
]

s2 = [
 {'type':'h','t':'١) الاستقلالية التنظيمية (المعيار 7.1)'},
 {'type':'p','t':'المعيار 7.1 يطلب أن يكون المدير التنفيذي للمراجعة في موقع يتيح له الوفاء بمسؤولياته، وأن يتقرر وظيفيًا إلى المجلس. التقرير الوظيفي يشمل: اعتماد الميثاق والخطة، تعيين وعزل المدير التنفيذي، تقييم أدائه، والاستماع إلى تقاريره مباشرة. التقرير الإداري إلى الإدارة العليا مقبول ما دام لا يمنحها سلطة على العمل أو النتائج.'},
 {'type':'h','t':'٢) حالات ضعف الاستقلالية التي تُسأل في الامتحان'},
 {'type':'table','title':'الحالة، لماذا هي ضعف، والمعالجة',
  'head':['الحالة','لماذا هي ضعف','المعالجة الصحيحة'],
  'rows':[
   ['تقرير وظيفي إلى المدير المالي','المراجع يخضع لمن يراجع حساباتهم','تعديل خط التقرير الوظيفي إلى المجلس'],
   ['ميزانية تُقرّها الإدارة التنفيذية وحدها','الموارد تُستخدم للضغط على النطاق','إشراف المجلس على الموارد (8.2)'],
   ['حجب الوصول إلى نظام أو طرف خارجي','تقييد النطاق يمنع تكوين رأي','توثيق القيد وإبلاغ المجلس (6.2 و11.2)'],
   ['طلب تعديل نتيجة أو حجبها','تهديد مباشر للموضوعية والاستقلالية','رفض التعديل ورفع الأمر للمجلس'],
   ['مراجع يعمل بدوام جزئي في إدارة مالية','مصلحة مباشرة في نتيجة المراجعة','استبعاد المراجع من المهمة'],
   ['مراجع جديد من إدارة راجعها سابقًا','معارف شخصية وضغط سابق','تبريد فترة أو استبعاد']]},
 {'type':'h','t':'٣) الموضوعية على مستوى الفرد (المعايير 2.1 و2.2 و2.3)'},
 {'type':'p','t':'المعيار 2.1: لا يخضع المراجع لأي تأثير يضعف حكمه المهني. المعيار 2.2 يطلب حماية الموضوعية بمعالجة ثلاثة مصادر: المراجعة الذاتية (تقييم عمل قام به)، والمعارف الشخصية (علاقة قوية أو عداء سابق)، وتضارب المصالح (مصلحة مالية أو وظيفية). المعيار 2.3 يطلب الإفصاح عن أي ضعف في الموضوعية للمستوى المناسب، وعدم المشاركة في المهمة إذا كان الضعف جوهريًا.'},
 {'type':'p','t':'الهدايا والمجاملات مثال متكرر: القاعدة ليست «الهدية الرمزية ممنوعة دائمًا»، بل هل يمكن أن تؤثر — أو يُنظر إليها كأنها تؤثر — على الحكم المهني. الهدية من مورد تحت المراجعة تُرفض أو تُفصح؛ الهدية من جهة لا علاقة لها بالعمل لا تُشكّل خطرًا.'},
 {'type':'h','t':'٤) نموذج الخطوط الثلاثة'},
 {'type':'table','title':'من يفعل ماذا في الخطوط الثلاثة',
  'head':['الخط','الدور','المسؤولية عن المخاطر'],
  'rows':[
   ['الأول','الإدارة التشغيلية: تشغيل الضوابط وإدارة المخاطر يوميًا','تملك المخاطر وتديرها'],
   ['الثاني','المخاطر والامتثال والجودة والمحاسبة: خبرة ورقابة ومراقبة','تقدّم دعمًا وإشرافًا، وتشارك في الإدارة'],
   ['الثالث','المراجعة الداخلية: تأكيد مستقل وموضوعي للمجلس والإدارة العليا','لا تملك مخاطر ولا تشغّل ضوابط']]},
 {'type':'p','t':'النموذج ليس هرمًا ولا يعني أن الإدارة العليا فوق الخطوط؛ الغرض منه توضيح أن التأكيد المستقل يجب أن يكون خارج من يدير المخاطر. حين تنتقل المراجعة الداخلية إلى عمل الخط الأول أو الثاني — تشغيل ضوابط، إعداد تقارير امتثال دورية، أو المشاركة في قرارات إدارية — تفقد موقعها كخط ثالث.'},
 {'type':'h','t':'٥) الضمانات الممكنة'},
 {'type':'ul','items':[
   'استبعاد المراجع من المهمة ونقلها إلى مراجع آخر لم يشارك في العمل.',
   'إشراف خارجي على المهمة (مقدم خدمة خارجي) عند ضعف داخلي.',
   'إفصاح مسبق للمجلس عن الضعف والضمانة المطبقة.',
   'تدوير المراجعين على المهام، وتحديد مدة بقاء المراجع في مهمة متكررة.',
   'مراجعة مستقلة لمخرجات الخدمة الاستشارية قبل اعتمادها.']},
]

s3 = [
 {'type':'p','t':'في السيناريوهات، ابحث عن الإشارة التي تحدد نوع التهديد: «صمّم»، «نفّذ»، «أشرف على التشغيل» ← مراجعة ذاتية. «صديق قديم»، «كان يعمل في هذا القسم» ← معارف شخصية. «يملك أسهمًا»، «عرض عليه وظيفة» ← تضارب مصالح. وبعد تحديد التهديد يأتي السؤال الثاني: هل المعالجة ضمانة فعلية أم مجرد إفصاح؟'},
 {'type':'table','title':'التهديد والمعالجة المقبولة',
  'head':['التهديد','مثال','المعالجة الأقوى'],
  'rows':[
   ['مراجعة ذاتية','مراجع صمّم ضوابط المخزون','نقل التقييم لمراجع آخر (الإفصاح وحده لا يكفي)'],
   ['معارف شخصية','علاقة صداقة مع مدير الفرع','تغيير المراجع'],
   ['تضارب مصالح','عرض عمل مستقبلي من إدارة تحت المراجعة','الاستبعاد والإفصاح'],
   ['ضغط إداري','طلب حذف ملاحظة','رفض ورفع للمجلس'],
   ['مجاملة','هدية من مورد تحت المراجعة','رفض الهدية أو الإفصاح قبل القبول']]},
 {'type':'p','t':'الإفصاح ليس علاجًا سحريًا: هو يوثّق التهديد، لكنه لا يجعل مراجعة الذات موضوعية. المعايير تطلب المعالجة أولًا، والإفصاح عند بقاء تهديد لا يمكن إزالته.'},
]

s4 = [
 {'type':'p','t':'شركة خدمات: المدير التنفيذي للمراجعة (CAE) يعمل بخط إداري إلى المدير المالي، وميزانية الوظيفة ١٫٢ مليون ريال تُقرّها الإدارة المالية. طُلب من الوظيفة إعداد تقرير امتثال شهري للجهة التنظيمية، وطلب مدير المشتريات أن يراجع فريق المراجعة عملية الشراء التي أدارها هو قبل عامين، كما عرض عليه مورد هدية بقيمة ٢٬٥٠٠ ريال قبل بدء مراجعة عقده.'},
 {'type':'table','title':'الوضع والتحليل والقرار',
  'head':['الوضع','التحليل','القرار'],
  'rows':[
   ['خط إداري إلى المدير المالي','مقبول شكليًا، لكن الخطر في سلطة الميزانية','عرض إشراف المجلس على الميزانية (8.2)'],
   ['إعداد تقرير امتثال شهري','عمل خط أول/ثانٍ يستهلك الوظيفة','رفض أو نقل الوظيفة مع بديل'],
   ['مراجعة شراء أدارها مدير المشتريات','لا مشكلة في المراجعة نفسها؛ المشكلة لو أدارها مراجع من الفريق','التحقق من عدم مشاركة الفريق في الإدارة، وإلا استبعاد من شارك'],
   ['هدية من مورد تحت المراجعة','تهديد موضوعية ظاهر','رفض الهدية أو الإفصاح قبل القبول']]},
 {'type':'calc','title':'أثر تقرير الامتثال الشهري على الخطة',
  'lines':[
   ['ساعات الخطة السنوية','٥٬٠٨٦ ساعة'],
   ['تقرير امتثال شهري (٤٠ ساعة × ١٢)','٤٨٠ ساعة'],
   ['نسبة الاستهلاك','٩٫٤٪'],
   ['ساعات مراجعة عالية المخاطر تُفقد سنويًا','٤٨٠ ساعة'],
   ['عدد المهام المتوسطة الممكن تنفيذها بدلًا منها (٤٨٠ ÷ ١٦٠)','٣ مهام']]},
 {'type':'p','t':'الصياغة للمجلس: «إعداد التقرير الشهري يستهلك ٩٫٤٪ من ساعات الوظيفة، أي ثلاث مهام عالية المخاطر سنويًا، ويضعنا في موقع من يُعدّ بيانات يقيّمها لاحقًا. نقترح أن تُعدّ الإدارة المالية التقرير، ونراجعه كمقدم تأكيد».'},
 {'type':'note','t':'لاحظ كيف تُبنى الإجابة: تحديد التهديد، ثم أثره بالأرقام، ثم بديل يحفظ الدور. هذا هو النمط الذي تكرره أسئلة الجزء الأول.'},
]

s5 = [
 {'type':'ul','items':[
   'الاستقلالية = موقع وخط تقرير. الموضوعية = حكم فردي بلا خضوع.',
   '7.1: تقرير وظيفي إلى المجلس. 2.1/2.2/2.3: الموضوعية وحمايتها والإفصاح.',
   'الحالات الخمس: خط تقرير غير مناسب، ميزانية بيد الإدارة، قيود نطاق أو وصول، ضغط على النتائج، عمل تنفيذي.',
   'الخطوط الثلاثة: الأول يملك المخاطر، الثاني يقدم خبرة ورقابة، الثالث تأكيد مستقل.',
   'الضمانات: نقل المهمة، إشراف خارجي، إفصاح مسبق، تدوير.',
   'الإفصاح يوثّق التهديد ولا يزيله.']},
 {'type':'note','t':'أخطاء شائعة: قبول خط إداري إلى المدير المالي «لأنه إداري فقط»؛ الظن أن الإفصاح يكفي لمراجعة ذاتية كاملة؛ اعتبار نموذج الخطوط الثلاثة تسلسلًا هرميًا؛ وقبول هدايا من جهات تحت المراجعة بذريعة العرف.'},
]

s6 = [
 {'type':'p','t':'الاستقلالية تُحمى بالموقع والموارد والإشراف، والموضوعية تُحمى بالحكم الفردي والمعالجات. نموذج الخطوط الثلاثة يحدد مكان التأكيد المستقل خارج من يدير المخاطر. كل تهديد له معالجة محددة، والإفصاح وحده لا يعالج مراجعة ذاتية.'},
 {'type':'ul','items':[
   'موقع الوظيفة وتقريرها الوظيفي هما عمود الاستقلالية.',
   'الميزانية نقطة ضغط حقيقية، وإشراف المجلس عليها ضرورة.',
   'قيود النطاق والوصول تُوثّق وتُبلَّغ، لا تُقبل بصمت.',
   'مراجعة الذات تُعالج بنقل المهمة أو الإشراف الخارجي.',
   'نموذج الخطوط الثلاثة يوضح الأدوار لا التسلسل.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل المراجع يقيّم عملًا شارك فيه؟','مراجعة ذاتية: نقل التقييم أو استبعاد المراجع'],
   ['هل الطلب يخص وظيفة من الخط الأول أو الثاني؟','رفض أو معالجة تعيد الوظيفة لموقعها كخط ثالث'],
   ['هل قُيّد النطاق أو الوصول؟','توثيق وإبلاغ المجلس (6.2 و11.2)'],
   ['هل الميزانية بيد الإدارة المراجَعة؟','إشراف المجلس على الموارد (8.2)'],
   ['هل الهدية من جهة تحت المراجعة؟','رفض أو إفصاح قبل القبول (2.1 و2.2)']]},
]

ar['mcq'] = [
 {'q':'أي ترتيب يمثل ضعفًا في الاستقلالية التنظيمية للمراجعة الداخلية؟',
  'opts':['تقرير وظيفي إلى لجنة المراجعة وتقرير إداري إلى الرئيس التنفيذي',
          'تقرير وظيفي إلى المدير المالي',
          'تقرير وظيفي إلى المجلس مع ميزانية يعتمدها المجلس',
          'تقرير وظيفي إلى لجنة المراجعة مع إشراف على الموارد من المجلس'],
  'a':1,
  'why':'التقرير الوظيفي إلى المدير المالي يجعل المراجع يخضع لمن يراجع أعماله. التقرير الإداري إلى الرئيس التنفيذي مقبول ما دام لا يمنحه سلطة على النطاق أو النتائج.'},
 {'q':'مراجع صمّم ضوابط عملية المشتريات قبل سنتين، ويُطلب منه الآن تقييم فعاليتها. ما المعالجة الأقوى؟',
  'opts':['الإفصاح عن التهديد فقط',
          'إجراء التقييم لأنه الأعلم بالتصميم',
          'نقل التقييم إلى مراجع آخر لم يشارك في التصميم',
          'تأجيل التقييم سنتين إضافيتين'],
  'a':2,
  'why':'هذه مراجعة ذاتية. الإفصاح يوثّق التهديد لكنه لا يجعله موضوعيًا؛ المعالجة الفعلية هي إسناد التقييم لشخص آخر أو فريق خارجي.'},
 {'q':'في نموذج الخطوط الثلاثة، ما دور الخط الثاني؟',
  'opts':['إدارة المخاطر والضوابط يوميًا',
          'تقديم خبرة ورقابة مساندة في المخاطر والامتثال والجودة',
          'تقديم تأكيد مستقل للمجلس',
          'اعتماد خطة المراجعة الداخلية'],
  'a':1,
  'why':'الخط الثاني (المخاطر والامتثال والجودة) يقدم خبرة وإشرافًا ورقابة مساندة. التأكيد المستقل هو الخط الثالث، والإدارة اليومية للمخاطر هي الخط الأول.'},
 {'q':'طلب مدير تنفيذي حذف ملاحظة من تقرير مراجعة. ما الإجراء الصحيح؟',
  'opts':['الحذف إذا كان الأثر محدودًا',
          'رفض الحذف ورفع الأمر إلى المجلس',
          'تأجيل التقرير لحين الاتفاق',
          'تعديل الصياغة لإرضاء الإدارة'],
  'a':1,
  'why':'الضغط لتغيير النتائج تهديد مباشر للاستقلالية والموضوعية. المعالجة هي الرفض والإبلاغ، لأن المجلس هو الجهة التي تحمي الوظيفة وتستقبل النتائج.'},
 {'q':'أي مما يلي يُعد تهديد موضوعية من نوع تضارب المصالح؟',
  'opts':['مراجع راجع قسمًا كان يعمل فيه قبل عامين',
          'مراجع يمتلك أسهمًا في شركة تحت المراجعة',
          'مراجع يستخدم برنامجًا جديدًا للتحليل',
          'مراجع حضر تدريبًا على المخاطر'],
  'a':1,
  'why':'المصلحة المالية المباشرة في نتيجة المراجعة تضارب مصالح. العمل السابق في القسم تهديد معارف شخصية، ويُعالج بالاستبعاد أو فترة تبريد.'},
 {'q':'متى يكون الإفصاح وحده معالجة غير كافية؟',
  'opts':['عند وجود هدية رمزية من جهة غير مراجَعة',
          'عند وجود مراجعة ذاتية كاملة لعمل قام به المراجع',
          'عند تغيير المراجع لمهمة مشابهة',
          'عند إبلاغ المجلس بقيود النطاق'],
  'a':1,
  'why':'المراجعة الذاتية تهديد لا يزول بالإفصاح؛ يبقى الحكم غير موضوعي. المعالجة هي نقل العمل إلى مراجع آخر، والإفصاح يُضاف لا يُغني.'},
 {'q':'الوظيفة تُكلَّف بإعداد تقارير امتثال شهرية للجهة التنظيمية. ما التصنيف الأدق؟',
  'opts':['خدمة تأكيد مشروعة',
          'عمل من الخط الأول أو الثاني يهدد موقع الوظيفة كخط ثالث',
          'خدمة استشارية مسموحة دائمًا',
          'مهمة تأكيد محدودة'],
  'a':1,
  'why':'إعداد تقارير الامتثال عمل تنفيذي. تولّيه يخرج الوظيفة من موقع التأكيد المستقل ويجعلها تقيّم عملًا تشارك في إنتاجه.'},
 {'q':'ما أفضل ضمانة عند وجود ضعف داخلي في الموضوعية لفريق المهمة؟',
  'opts':['تأجيل المهمة سنة',
          'إشراف خارجي على المهمة أو نقلها لمقدم خدمة خارجي',
          'إخفاء الضعف عن المجلس',
          'تقليل حجم العينة'],
  'a':1,
  'why':'الإشراف الخارجي أو النقل الخارجي يعالج التهديد فعليًا، مع الإفصاح للمجلس. التأجيل والتقليل لا يعالجان سبب الضعف.'},
]

en = {}
en['title'] = 'Independence, objectivity and the Three Lines Model'
en['sub'] = ('Part 1 · Section A — situations that impair independence, the board’s and the CAE’s responsibility to '
             'protect it, budget and scope restrictions, and the Three Lines Model that keeps internal audit out of the '
             'first and second lines.')

en['tree'] = [
 {'t': 'Independence (organizational)', 'kids': [
   'Where the function sits and to whom it reports functionally',
   'Standard 7.1: functional line to the board',
   'Board protection of the function (8.1)',
   'Sufficient resources (8.2)']},
 {'t': 'Objectivity (individual)', 'kids': [
   'Standard 2.1: no subordination of judgement',
   '2.2: safeguarding objectivity (self-review, familiarity, conflicts)',
   '2.3: disclosing impairments',
   'Gifts and favours']},
 {'t': 'Impairments of independence', 'kids': [
   'An inappropriate functional reporting line',
   'A budget approved by those being audited',
   'Scope or access restrictions',
   'Pressure to suppress or change results',
   'Executive work inside the first or second line']},
 {'t': 'The Three Lines Model', 'kids': [
   'First line: operational management owns and manages risk',
   'Second line: risk, compliance and quality provide expertise and oversight',
   'Third line: internal audit gives independent, objective assurance',
   'Not a hierarchy, and it does not remove management’s responsibility']},
 {'t': 'Safeguards', 'kids': [
   'Reassign the engagement to another auditor or an external team',
   'External supervision of the engagement',
   'Disclosure to the board before starting',
   'Rotation and time limits on roles']},
]

en_s1 = [
 {'type':'p','t':'Independence and objectivity are not charter slogans; they are states measured by concrete situations. Who approves the audit budget? To whom does the CAE report functionally? What happens when an executive asks for a finding to be deleted? And what if an auditor reviews a system they designed two years ago?'},
 {'type':'p','t':'Independence is about position: the function must sit outside the executive line it audits. Objectivity is about the person: every auditor must reach conclusions without subordinating judgement to someone else’s view or to their own interest. A function can be organizationally independent while an individual auditor is not objective, and that is no less serious.'},
 {'type':'note','t':'Exam rule: whenever an auditor “designed”, “implemented” or “managed” something and is then asked to assess it, the answer is a role conflict (self-review), and the fix is a safeguard, not a courtesy.'},
]

en_s2 = [
 {'type':'h','t':'1) Organizational independence (Standard 7.1)'},
 {'type':'p','t':'Standard 7.1 requires the CAE to be positioned so the function can fulfil its responsibilities, reporting functionally to the board. The functional line covers approving the charter and plan, appointing and removing the CAE, evaluating performance, and hearing the CAE directly. An administrative line to senior management is acceptable as long as it carries no authority over the work or the conclusions.'},
 {'type':'h','t':'2) Independence impairments the exam uses'},
 {'type':'table','title':'Situation, why it impairs, and the right treatment',
  'head':['Situation','Why it impairs','Correct treatment'],
  'rows':[
   ['Functional line to the CFO','The auditor answers to the person whose records are audited','Move the functional line to the board'],
   ['Budget set by executive management alone','Resources become leverage over scope','Board oversight of resources (8.2)'],
   ['Access blocked to a system or third party','Scope restriction prevents a conclusion','Document and report to the board (6.2, 11.2)'],
   ['Request to change or withhold a result','Direct threat to objectivity and independence','Refuse and escalate to the board'],
   ['An auditor working part-time in finance','A direct interest in the result','Exclude the auditor from the engagement'],
   ['A new auditor from a unit they audited','Familiarity and prior pressure','Cooling-off period or exclusion']]},
 {'type':'h','t':'3) Objectivity at the individual level (Standards 2.1, 2.2, 2.3)'},
 {'type':'p','t':'Standard 2.1: the auditor does not subordinate judgement to any influence. Standard 2.2 requires safeguarding objectivity against three sources: self-review (assessing your own work), familiarity (a strong relationship or a past conflict), and conflicts of interest (a financial or employment interest). Standard 2.3 requires disclosing impairments to the appropriate level and stepping away where the impairment is significant.'},
 {'type':'p','t':'Gifts are a recurring example. The rule is not that every token gift is banned; the question is whether it could influence, or appear to influence, professional judgement. A gift from a supplier under review is declined or disclosed; a gift from an unrelated party creates no threat.'},
 {'type':'h','t':'4) The Three Lines Model'},
 {'type':'table','title':'Who does what in the Three Lines Model',
  'head':['Line','Role','Risk ownership'],
  'rows':[
   ['First','Operational management: runs controls and manages risk daily','Owns and manages risk'],
   ['Second','Risk, compliance, quality and accounting: expertise and oversight','Supports and monitors, participates in management'],
   ['Third','Internal audit: independent, objective assurance to the board and senior management','Owns no risk and operates no controls']]},
 {'type':'p','t':'The model is not a hierarchy and does not put senior management above the lines. Its purpose is to keep independent assurance outside the people who manage risk. When internal audit moves into first- or second-line work (operating controls, producing routine compliance reports, or joining management decisions) it loses its third-line position.'},
 {'type':'h','t':'5) Available safeguards'},
 {'type':'ul','items':[
   'Reassign the engagement to an auditor who did not take part in the work.',
   'Use external supervision (an external provider) where the internal safeguard is weak.',
   'Disclose the impairment and the safeguard to the board before starting.',
   'Rotate auditors across engagements and limit how long one auditor stays on a recurring area.',
   'Have advisory outputs reviewed independently before they are issued.']},
]

en_s3 = [
 {'type':'p','t':'In scenarios, look for the word that names the threat: “designed”, “implemented”, “supervised operations” means self-review; “old friend”, “used to work in that unit” means familiarity; “owns shares”, “was offered a job” means a conflict of interest. Then ask the second question: is the treatment a real safeguard or only a disclosure?'},
 {'type':'table','title':'Threat, example, strongest treatment',
  'head':['Threat','Example','Strongest treatment'],
  'rows':[
   ['Self-review','An auditor designed inventory controls','Assign the assessment to another auditor (disclosure alone is not enough)'],
   ['Familiarity','A close friendship with the branch manager','Change the auditor'],
   ['Conflict of interest','A job offer from the unit under review','Exclude and disclose'],
   ['Management pressure','A request to delete a finding','Refuse and escalate to the board'],
   ['Gifts','A gift from a supplier under review','Decline, or disclose before accepting']]},
 {'type':'p','t':'Disclosure is not a cure-all: it records the threat but does not make self-review objective. The Standards require the impairment to be addressed first, with disclosure where a threat cannot be removed.'},
]

en_s4 = [
 {'type':'p','t':'A services company: the CAE reports administratively to the CFO, and the function’s SAR 1.2 million budget is approved by finance. The function is asked to produce a monthly regulatory compliance report, the procurement manager asks the team to review the purchasing process he ran two years ago, and a supplier offers the CAE a SAR 2,500 gift before the contract audit begins.'},
 {'type':'table','title':'Situation, analysis, decision',
  'head':['Situation','Analysis','Decision'],
  'rows':[
   ['Administrative line to the CFO','Formally acceptable, but budget power is the real risk','Put budget oversight with the board (8.2)'],
   ['Monthly compliance report','First/second-line work that consumes the function','Decline, or transfer it with an alternative'],
   ['Reviewing procurement the manager ran','Fine in itself unless a team member managed it','Confirm no team member was involved; otherwise exclude them'],
   ['Gift from a supplier under review','A clear objectivity threat','Decline, or disclose before accepting']]},
 {'type':'calc','title':'Effect of the monthly compliance report on the plan',
  'lines':[
   ['Annual plan hours','5,086 hours'],
   ['Monthly report (40 hours × 12)','480 hours'],
   ['Share consumed','9.4%'],
   ['High-risk audit hours lost each year','480 hours'],
   ['Medium engagements that could have run instead (480 ÷ 160)','3 engagements']]},
 {'type':'p','t':'Wording for the board: “Producing the monthly report consumes 9.4% of the function’s hours, three high-risk engagements a year, and puts us in the position of preparing data we later assess. We propose that finance prepares the report and we review it as an assurance provider.”'},
 {'type':'note','t':'Note the shape of the answer: name the threat, quantify it, then offer an alternative that preserves the role. That pattern repeats across Part 1 questions.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Independence = position and reporting line. Objectivity = individual judgement without subordination.',
   '7.1: functional line to the board. 2.1/2.2/2.3: objectivity, safeguards, disclosure.',
   'Five impairments: wrong reporting line, budget held by management, scope or access limits, pressure on results, executive work.',
   'Three Lines: first owns risk, second provides expertise and oversight, third gives independent assurance.',
   'Safeguards: reassignment, external supervision, prior disclosure, rotation.',
   'Disclosure records a threat; it does not remove it.']},
 {'type':'note','t':'Common mistakes: accepting an administrative line to the CFO “because it is only administrative”; assuming disclosure cures a full self-review; treating the Three Lines Model as a hierarchy; accepting gifts from parties under review on customary grounds.'},
]

en_s6 = [
 {'type':'p','t':'Independence is protected by position, resources and oversight; objectivity by individual judgement and treatment. The Three Lines Model places independent assurance outside those who manage risk. Every threat has a specific treatment, and disclosure alone never cures self-review.'},
 {'type':'ul','items':[
   'The function’s position and functional line are the backbone of independence.',
   'The budget is a real point of leverage; board oversight of resources is essential.',
   'Scope and access restrictions are documented and reported, never accepted silently.',
   'Self-review is treated by reassignment or external supervision.',
   'The Three Lines Model clarifies roles, not rank.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Is the auditor assessing work they took part in?','Self-review: reassign the assessment or exclude the auditor'],
   ['Is the request first- or second-line work?','Decline, or restructure so the function stays third line'],
   ['Was scope or access restricted?','Document and report to the board (6.2, 11.2)'],
   ['Is the budget controlled by the audited management?','Board oversight of resources (8.2)'],
   ['Is the gift from a party under review?','Decline or disclose before accepting (2.1, 2.2)']]},
]

en['mcq'] = [
 {'q':'Which arrangement impairs the organizational independence of internal audit?',
  'opts':['Functional line to the audit committee and administrative line to the CEO',
          'Functional line to the CFO',
          'Functional line to the board with a board-approved budget',
          'Functional line to the audit committee with board oversight of resources'],
  'a':1,
  'why':'A functional line to the CFO makes the auditor answer to the person whose work is audited. An administrative line to the CEO is acceptable when it carries no authority over scope or conclusions.'},
 {'q':'An auditor designed procurement controls two years ago and is now asked to assess their effectiveness. What is the strongest treatment?',
  'opts':['Disclose the threat only',
          'Perform the assessment because they know the design best',
          'Assign the assessment to another auditor who did not design it',
          'Postpone the assessment for another two years'],
  'a':2,
  'why':'This is self-review. Disclosure records the threat but does not restore objectivity; the real treatment is to assign the work to someone else or to an external team.'},
 {'q':'In the Three Lines Model, what is the second line’s role?',
  'opts':['Managing risk and controls day to day',
          'Providing expertise and complementary oversight on risk, compliance and quality',
          'Providing independent assurance to the board',
          'Approving the internal audit plan'],
  'a':1,
  'why':'The second line provides expertise, monitoring and oversight. Independent assurance is the third line, and day-to-day risk management is the first line.'},
 {'q':'An executive asks for a finding to be removed from a report. What is the correct action?',
  'opts':['Remove it if the impact is minor',
          'Refuse and escalate to the board',
          'Delay the report until agreement is reached',
          'Reword it to satisfy management'],
  'a':1,
  'why':'Pressure to change results is a direct threat to independence and objectivity. The treatment is refusal and escalation, because the board is the body that protects the function and receives its results.'},
 {'q':'Which situation is a conflict of interest rather than familiarity?',
  'opts':['An auditor reviewing a unit they worked in two years ago',
          'An auditor owning shares in a company under review',
          'An auditor using new analytics software',
          'An auditor attending risk training'],
  'a':1,
  'why':'A direct financial interest in the outcome is a conflict of interest. Prior employment in the unit is familiarity, treated by exclusion or a cooling-off period.'},
 {'q':'When is disclosure alone an insufficient treatment?',
  'opts':['A token gift from an unrelated party',
          'A full self-review of work the auditor performed',
          'Rotating an auditor to a similar engagement',
          'Informing the board of a scope limitation'],
  'a':1,
  'why':'Self-review does not disappear with disclosure; the judgement remains non-objective. The work must move to another auditor, with disclosure added rather than substituted.'},
 {'q':'The function is asked to produce monthly regulatory compliance reports. What is the most accurate classification?',
  'opts':['A legitimate assurance service',
          'First- or second-line work that threatens the function’s third-line position',
          'An advisory service that is always acceptable',
          'A limited assurance engagement'],
  'a':1,
  'why':'Producing compliance reports is executive work. Taking it on moves the function out of independent assurance and into assessing work it helps produce.'},
 {'q':'What is the best safeguard when a team’s objectivity is impaired internally?',
  'opts':['Postpone the engagement for a year',
          'External supervision of the engagement, or transferring it to an external provider',
          'Keep the impairment from the board',
          'Reduce the sample size'],
  'a':1,
  'why':'External supervision or transfer actually addresses the impairment, with disclosure to the board. Delay and smaller samples do not change the cause.'},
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

d = {'slug':'c1-03','crumb_ar':'الجزء الأول · القسم أ · الموضوع ٣','crumb_en':'Part 1 · Section A · Topic 3',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-03.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
