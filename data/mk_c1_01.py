# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'طبيعة المراجعة الداخلية ورسالتها وميثاقها'
ar['sub'] = ('الجزء الأول · القسم أ (طبيعة المراجعة الداخلية) — بيان الغرض وتعريف المراجعة الداخلية، '
             'التفويض، عناصر الميثاق المطلوبة، وأدوار المجلس والإدارة العليا والمدير التنفيذي للمراجعة، '
             'مع المعايير 6.1 و6.2 و6.3 من المعايير العالمية.')

ar['tree'] = [
 {'t': 'بيان الغرض (Purpose of Internal Auditing)', 'kids': [
   'تعزيز قدرة المنشأة على خلق القيمة وحمايتها واستدامتها',
   'تأكيد مستقل قائم على المخاطر + مشورة + بصيرة + استشراف',
   'يخدم المجلس والإدارة العليا، لا الإدارة التنفيذية وحدها']},
 {'t': 'تعريف المراجعة الداخلية', 'kids': [
   'خدمة تأكيد واستشارات',
   'مستقلة وموضوعية',
   'منهج منظم ومنضبط',
   'تقييم وتحسين فعالية الحوكمة وإدارة المخاطر والرقابة']},
 {'t': 'التفويض (Mandate) — 6.1', 'kids': [
   'السلطة والدور والمسؤوليات',
   'يمنحه المجلس',
   'يُوثَّق كتابةً في الميثاق']},
 {'t': 'الميثاق (Charter) — 6.2', 'kids': [
   'الغرض والالتزام بالمعايير العالمية',
   'النطاق والصلاحيات وحق الوصول',
   'موقع الوظيفة وخطوط التقرير',
   'دور المدير التنفيذي للمراجعة وإشراف المجلس',
   'خدمات التأكيد وحدود الخدمات الاستشارية']},
 {'t': 'شروط الفعالية', 'kids': [
   'استقلالية تنظيمية وموضوعية',
   'كفاءة وموارد كافية',
   'وصول غير مقيّد للأشخاص والمعلومات',
   'دعم المجلس والإدارة العليا',
   'منهجية مكتوبة وبرنامج جودة']},
 {'t': 'أدوار الأطراف', 'kids': [
   'المجلس: إقرار الميثاق والخطة، حماية الاستقلالية، تعيين وعزل CAE',
   'الإدارة العليا: الدعم والوصول والموارد والاستجابة للنتائج',
   'المدير التنفيذي للمراجعة: التنفيذ والتقارير والإبلاغ عن أي ضعف']},
]

s1 = [
 {'type':'p','t':'المراجعة الداخلية ليست «شرطة» داخل المنشأة، وليست مدققًا ثانيًا للحسابات. هي وظيفة مستقلة عن الإدارة التنفيذية، تعطي المجلس والإدارة العليا تأكيدًا موضوعيًا بأن الحوكمة وإدارة المخاطر والرقابة تعمل فعلًا، وتضيف إليها بصيرة واستشرافًا: أين تتعرض المنشأة للخطر قبل أن يقع، وأي ضابط ينقص، وأي قرار يحتاج مراجعة.'},
 {'type':'p','t':'بيان الغرض في المعايير العالمية السارية من يناير ٢٠٢٥ يضع الفكرة في جملة واحدة: المراجعة الداخلية تقوّي قدرة المنشأة على خلق القيمة وحمايتها واستدامتها، بأن تمنح المجلس والإدارة تأكيدًا مستقلًا قائمًا على المخاطر، ومشورة وبصيرة واستشرافًا. أي سؤال في الامتحان يسأل «ما غرض المراجعة الداخلية؟» فالجواب ليس «كشف الأخطاء»، بل تقوية خلق القيمة وحمايتها.'},
 {'type':'p','t':'السلطة لا تأتي من الإدارة التنفيذية ولا من المدير المالي ولا من المدقق الخارجي. تأتي من المجلس، وتُوثَّق كتابةً في الميثاق، وتُمارَس من خلال خط تقرير وظيفي إلى المجلس أو لجنة المراجعة. هذا التسلسل الثلاثي (المجلس يمنح، الميثاق يوثّق، خط التقرير الوظيفي يحمي) هو أكثر ما يُختبر في القسم الأول: من يوافق؟ من يعزل المدير التنفيذي للمراجعة؟ ما الذي يجب أن يحتويه الميثاق؟ وماذا يفعل المدير التنفيذي عندما يُقيَّد وصوله؟'},
 {'type':'note','t':'قاعدة تحكم الفصل: بلا ميثاق مكتوب معتمد من المجلس، لا توجد وظيفة مراجعة داخلية متوافقة مع المعايير، حتى لو كانت تعمل وتصدر تقارير. العمل بلا تفويض مكتوب ضعف في التصميم، لا مجرد نقص في الورق.'},
]

s2 = [
 {'type':'h','t':'١) بيان الغرض وتعريف المراجعة الداخلية'},
 {'type':'p','t':'التعريف المتعارف عليه: المراجعة الداخلية خدمة تأكيد واستشارات، مستقلة وموضوعية، تُصمَّم لتضيف قيمة وتُحسّن عمليات المنشأة، وتعينها على تحقيق أهدافها بأن تتبع منهجًا منظمًا ومنضبطًا في تقييم وتحسين فعالية الحوكمة وإدارة المخاطر والرقابة. أربعة عناصر تُسأل عنها حرفيًا: الاستقلالية، الموضوعية، الجمع بين التأكيد والاستشارات، والمنهج المنظم.'},
 {'type':'p','t':'الاستقلالية شرط تنظيمي: موقع الوظيفة وخط تقريرها. الموضوعية شرط شخصي وسلوكي: حالة ذهنية لكل مراجع على حدة، وقد تُختبر بأربع كلمات هي «لا خضوع لرأي غيرك». الفرق بينهما سؤال متكرر: مؤسسة قد تكون مستقلة تنظيميًا وفيها مراجع غير موضوعي (لأنه راجع عملًا صممه هو)، والعكس.'},
 {'type':'h','t':'٢) شروط فعالية وظيفة المراجعة الداخلية'},
 {'type':'ul','items':[
   'تفويض معتمد من المجلس وموثّق في ميثاق محدث.',
   'استقلالية تنظيمية: خط تقرير وظيفي إلى المجلس، وتقرير إداري إلى الإدارة العليا لا يمنحها سلطة على العمل.',
   'موارد كافية: عدد ومهارات وميزانية وأدوات تتناسب مع خطة قائمة على المخاطر.',
   'وصول غير مقيّد إلى الأشخاص والسجلات والأنظمة والممتلكات، بما فيها الأنظمة التي تديرها أطراف خارجية.',
   'كفاءة: مؤهل علمي وخبرة وشهادات وتطوير مهني مستمر (المعيار 3.1 و3.2).',
   'دعم فعلي من المجلس والإدارة العليا (المعيار 6.3): موارد، ووصول، واستجابة للنتائج.',
   'منهجية مكتوبة وبرنامج لتحسين الجودة (المعايير 9.3 و12).']},
 {'type':'h','t':'٣) التفويض: من يمنحه وما محتواه (المعيار 6.1)'},
 {'type':'p','t':'التفويض هو السلطة والدور والمسؤوليات الممنوحة لوظيفة المراجعة الداخلية. المعيار 6.1 يطلب أن يحدد المجلس بالتشاور مع الإدارة العليا والمدير التنفيذي للمراجعة: الغرض من الوظيفة، والسلطة التي تملكها، والمسؤوليات التي تقوم بها، وأن يوثّق ذلك في الميثاق. من الناحية العملية: التفويض يجيب على سؤالين — «ماذا يحق لنا أن نراجع؟» و«إلى أي مدى نصل في المعلومات والأشخاص؟».'},
 {'type':'p','t':'نقطة دقيقة في الامتحان: التفويض لا يشمل سلطة تنفيذية. المراجع الداخلي لا يوقع على قرار، ولا يعتمد صرفًا، ولا يصمم ضابطًا ثم يشهد بأنه فعّال. لو طُلب منه ذلك فهو ينتقل من الخط الثالث إلى الخط الأول أو الثاني، وهذا يهدد استقلاليته.'},
 {'type':'h','t':'٤) الميثاق: العناصر المطلوبة (المعيار 6.2)'},
 {'type':'p','t':'الميثاق وثيقة رسمية معتمدة من المجلس، تُراجع دوريًا (عمليًا سنويًا أو عند أي تغيير جوهري). المعيار 6.2 يحدد ما يجب أن تحتويه. الجدول التالي يجمع العناصر بصيغة قابلة للحفظ:'},
 {'type':'table','title':'عناصر الميثاق المطلوبة في المعيار 6.2 وما يعنيه كل عنصر عمليًا',
  'head':['العنصر','ما يجب أن يقوله الميثاق','لماذا يهم في الامتحان'],
  'rows':[
   ['الغرض والرسالة','بيان غرض المراجعة الداخلية داخل المنشأة','السؤال: ما أول بند في الميثاق؟'],
   ['الالتزام بالمعايير','التزام صريح بالمعايير العالمية للمراجعة الداخلية','بدونه لا يمكن ادعاء التوافق'],
   ['التفويض','السلطة والدور والمسؤوليات الممنوحة','مصدر شرعية العمل'],
   ['النطاق','ما يُراجع: الحوكمة والمخاطر والرقابة، وكل الأنشطة والأنظمة','هل يستطيع مراجعة نشاط بعينه؟'],
   ['حق الوصول','وصول غير مقيّد للأشخاص والسجلات والأنظمة والممتلكات','أكثر بند يُخالف عمليًا'],
   ['الموقع والتقارير','خط التقرير الوظيفي إلى المجلس، والإداري إلى الإدارة العليا','يحمي الاستقلالية'],
   ['دور المدير التنفيذي للمراجعة','مسؤوليته عن الوظيفة وتقاريرها وتقييم المخاطر','من يمثل الوظيفة أمام المجلس'],
   ['الخدمات','خدمات التأكيد والاستشارات وحدودها','يمنع الانزلاق للاستشارات المفرطة'],
   ['الجودة','الالتزام ببرنامج تحسين الجودة والتقييم الخارجي','المعايير 8.4 و12'],
   ['الإشراف','دور المجلس في الإشراف على الوظيفة','من يحمي الاستقلالية عند الخلاف']]},
 {'type':'h','t':'٥) أدوار المجلس والإدارة العليا والمدير التنفيذي (المعيار 6.3)'},
 {'type':'table','title':'من يفعل ماذا',
  'head':['الطرف','المسؤوليات الأساسية'],
  'rows':[
   ['المجلس / لجنة المراجعة','إقرار الميثاق، اعتماد الخطة القائمة على المخاطر، استلام النتائج ومناقشتها، حماية استقلالية الوظيفة، تعيين وعزل المدير التنفيذي للمراجعة، الإشراف على الجودة'],
   ['الإدارة العليا','توفير الموارد والوصول، دعم الوظيفة أمام بقية الإدارات، الاستجابة لخطط التصحيح، عدم التدخل في نطاق العمل أو النتائج'],
   ['المدير التنفيذي للمراجعة (CAE)','إدارة الوظيفة وفق الميثاق والمعايير، إعداد الخطة، توصيل النتائج، الإبلاغ الفوري عن أي ضعف في الاستقلالية أو الموارد أو الوصول، رفع ما لا تستجيب له الإدارة إلى المجلس'],
   ['المدقق الخارجي','مقدم تأكيد مستقل من خارج المنشأة؛ يُنسَّق معه ويُعتمد على عمله بشرط تقييم كفايته (المعيار 9.5)، ولا يحل محل المراجعة الداخلية']]},
 {'type':'h','t':'٦) خط التقرير الوظيفي مقابل الإداري'},
 {'type':'p','t':'خط التقرير الوظيفي (functional) يخص صلاحيات الوظيفة: إقرار الميثاق والخطة، تعيين وعزل المدير التنفيذي، تقييم الأداء، والاستماع إلى تقاريره مباشرة. خط التقرير الإداري (administrative) يخص تشغيل الوظيفة اليومي: الميزانية، الموافقة على الإجازات، البريد الإلكتروني، الوصول للأنظمة. الخطر العملي أن يتحول الخط الإداري إلى سلطة فعلية: مدير مالي يوافق على ميزانية المراجعة ويستقبل تقاريرها يستطيع أن يقيّد نطاقها بلا قرار رسمي.'},
 {'type':'h','t':'٧) ما يفسد الفعالية عمليًا'},
 {'type':'ul','items':[
   'ميثاق قديم لم يُحدَّث بعد تغيير الهيكل أو التوسع في أنشطة جديدة.',
   'تقرير وظيفي إلى المدير المالي أو إلى مدير الامتثال.',
   'ميزانية تُقرّها الإدارة التنفيذية دون علم المجلس.',
   'حجب الوصول إلى نظام أو إلى طرف خارجي بحجة السرية التجارية.',
   'تحويل الوظيفة إلى خط أول: تشغيل ضوابط، أو إعداد تقارير إدارية دورية، أو تنفيذ إجراءات تصحيحية بنفسها.',
   'غياب برنامج جودة وتقييم خارجي كل خمس سنوات.']},
]

s3 = [
 {'type':'p','t':'في أسئلة التطبيق المهني، يُعطى سيناريو فيه خلل في السلطة أو التفويض، والمطلوب هو «الإجراء الأول الصحيح». القاعدة: الإجراء الأول دائمًا هو توثيق الخلل ورفعه إلى المستوى الذي يملك السلطة — المجلس أو لجنة المراجعة — لا محاولة إصلاح العلاقة مع الإدارة التنفيذية على حساب المعايير.'},
 {'type':'table','title':'علامات صحة الوظيفة مقابل علامات الخطر',
  'head':['علامة صحة','علامة خطر'],
  'rows':[
   ['ميثاق معتمد من المجلس ومُراجع خلال آخر ١٢ شهرًا','ميثاق غير موجود أو موقّع من المدير المالي'],
   ['تقرير وظيفي إلى لجنة المراجعة','تقرير وظيفي إلى المدير المالي أو مدير الامتثال'],
   ['خطة معتمدة من المجلس قبل بداية السنة','خطة يقرّها الرئيس التنفيذي ثم تُبلَّغ للمجلس'],
   ['وصول دائم للأنظمة والسجلات','وصول يُطلب بإذن مسبق من الإدارة في كل مهمة'],
   ['إبلاغ المجلس بأي قيد على النطاق','قبول القيود «مؤقتًا» دون إبلاغ'],
   ['ميزانية كافية لتغطية الخطة','الخطة تُقصّ لتوافق الميزانية بلا قرار من المجلس']]},
 {'type':'p','t':'الميثاق يُراجع عند: تغيير في القيادة (CAE جديد أو مجلس جديد)، تغيير في هيكل المنشأة أو أنشطتها، توسّع في الخدمات الاستشارية، أو تغيير في المتطلبات التنظيمية. المراجعة ليست إعادة كتابة كل سنة، لكن إثبات أنها تمت وأن المجلس أقرّها.'},
 {'type':'p','t':'عند نقص الموارد، الحل ليس تقليص النطاق بصمت. المدير التنفيذي للمراجعة يوثّق أثر النقص على الخطة (ساعات، مخاطر غير مغطاة، دورات مراجعة أطول) ويرفعه للمجلس ليقرر: موارد إضافية، أو خدمات مشتركة، أو قبول رسمي لمخاطر التغطية. القرار قرار المجلس، ومسؤولية الإبلاغ مسؤولية المدير التنفيذي.'},
]

s4 = [
 {'type':'p','t':'شركة «الوفرة للتوزيع»: ٦ فروع، إيرادات ٤٨٠ مليون ريال، ٤ مراجعين داخليين، ومدير تنفيذي للمراجعة عُيّن حديثًا. الوضع الذي وجده عند الاستلام:'},
 {'type':'table','title':'الوضع كما وجده المدير التنفيذي الجديد',
  'head':['البند','الوضع','الحكم مقابل المعايير'],
  'rows':[
   ['الميثاق','آخر تحديث ٢٠١٦، موقّع من الرئيس التنفيذي فقط','مخالفة 6.2 — لا اعتماد من المجلس'],
   ['خط التقرير الوظيفي','إلى المدير المالي','مخالفة 7.1 — استقلالية تنظيمية'],
   ['الوصول للأنظمة','وصول لقراءة فقط إلى نظام المشتريات، وبإذن مسبق','مخالفة 6.2 — حق وصول مقيّد'],
   ['الخطة السنوية','يقرّها الرئيس التنفيذي وتُرفع للمجلس للعلم','مخالفة 9.4 — الخطة تُعتمد من المجلس'],
   ['الخدمات','٦٠٪ من وقت الفريق في إعداد تقارير مطابقة للجهة التنظيمية','خطر انتقال إلى الخط الأول'],
   ['الجودة','لا يوجد تقييم داخلي ولا خارجي','مخالفة 8.4 و12']]},
 {'type':'p','t':'حساب الموارد قبل أي قرار — لأن طلب موارد إضافية بلا رقم لا يُقرّ:'},
 {'type':'calc','title':'الساعات المتاحة للمهام مقارنة بحجم العمل المطلوب',
  'lines':[
   ['٤ مراجعين × ١٬٧٠٠ ساعة سنويًا','٦٬٨٠٠ ساعة'],
   ['خصم إجازات وتدريب (١٢٪)','− ٨١٦ ساعة'],
   ['الصافي بعد الخصم','٥٬٩٨٤ ساعة'],
   ['خصم إدارة وإشراف وتطوير منهجية (١٥٪ من الصافي)','− ٨٩٨ ساعة'],
   ['الساعات المتاحة فعلًا للمهام','٥٬٠٨٦ ساعة'],
   ['حجم العمل المقدّر لتغطية كل المخاطر مرة واحدة','٩٬٢٠٠ ساعة'],
   ['نسبة التغطية السنوية','٥٥٪'],
   ['طول دورة المراجعة الناتجة (٩٬٢٠٠ ÷ ٥٬٠٨٦)','≈ ١٫٨ سنة']]},
 {'type':'p','t':'القراءة: تغطية ٥٥٪ تعني أن بعض المخاطر العالية لن تُراجع إلا كل نحو ٢٢ شهرًا، وهو أطول من الدورة السنوية التي يفترضها المجلس. الحل الأول ليس «نشتغل أسرع»، بل إعادة ترتيب: تركيز الخطة على المخاطر الأعلى، وتقليل العمل الذي انتقل خطأً إلى الخط الأول، ثم عرض الفجوة على المجلس بقرار واضح: مراجع إضافي (٤٨٠ ألف ريال سنويًا تقديريًا لمراجع واحد)، أو خدمات مشتركة لمراجعة تقنية المعلومات، أو قبول رسمي لمخاطر التغطية.'},
 {'type':'p','t':'الترتيب الصحيح للخطوات: (١) توثيق الفجوات مقابل أرقام المعايير، (٢) إعداد ميثاق جديد يشمل حق الوصول والتقارير الوظيفية، (٣) رفعه للمجلس للاعتماد مع خطة قائمة على المخاطر، (٤) تسوية خط التقرير الوظيفي، (٥) عرض قرار الموارد. الخطأ الشائع في الامتحان: أن يبدأ المدير التنفيذي بتعديل الخطة مع الإدارة التنفيذية قبل اعتماد الميثاق من المجلس.'},
 {'type':'note','t':'لاحظ: كل رقم في الحالة قابل للحساب بالآلة الحاسبة، وهذا مقصود. أسئلة CIA لا تطلب معادلات معقدة، لكنها تطلب قراءة رقم واتخاذ قرار عليه.'},
]

s5 = [
 {'type':'ul','items':[
   'غرض المراجعة الداخلية = تعزيز خلق القيمة وحمايتها واستدامتها (لا كشف الأخطاء فقط).',
   'التعريف: تأكيد + استشارات، مستقلة + موضوعية، منهج منظم، تقييم الحوكمة والمخاطر والرقابة.',
   'السلطة من المجلس، تُوثّق في الميثاق، وتُمارَس عبر خط تقرير وظيفي.',
   'الميثاق: غرض، التزام بالمعايير، تفويض، نطاق، وصول، موقع وتقارير، دور CAE، خدمات، جودة، إشراف.',
   'الاستقلالية = موقع تنظيمي. الموضوعية = حالة ذهنية شخصية.',
   'حق الوصول غير المقيّد بند في الميثاق، وقيّده مخالفة لا «إجراء إداري».',
   'الخطة السنوية تُعتمد من المجلس، لا من الإدارة التنفيذية.',
   'نقص الموارد يُبلَّغ للمجلس مع أثره بالأرقام، ولا يُغطى بتقليص صامت للنطاق.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار توقيع الرئيس التنفيذي على الميثاق كافيًا؛ الظن أن خط التقرير الإداري إلى المدير المالي مقبول إذا كان «لأغراض إدارية فقط»؛ تحويل عمل المراجعة إلى إعداد تقارير تنظيمية دورية؛ وقبول قيود على النطاق دون إبلاغ المجلس.'},
]

s6 = [
 {'type':'p','t':'المراجعة الداخلية وظيفة مستقلة وموضوعية تمنح المجلس والإدارة تأكيدًا ومشورة وبصيرة واستشرافًا، وغرضها تقوية قدرة المنشأة على خلق القيمة وحمايتها واستدامتها. سلطتها تأتي من المجلس وتُوثّق في الميثاق، وتُحمى بخط تقرير وظيفي إلى المجلس، وبدعم فعلي من الإدارة العليا، وموارد كافية، ووصول غير مقيّد.'},
 {'type':'ul','items':[
   'بيان الغرض: خلق القيمة وحمايتها واستدامتها.',
   'التعريف: تأكيد واستشارات، استقلالية وموضوعية، منهج منظم، تقييم الحوكمة والمخاطر والرقابة.',
   '6.1 التفويض: المجلس يحدد السلطة والدور والمسؤوليات.',
   '6.2 الميثاق: عشر عناصر، أهمها النطاق وحق الوصول والتقارير الوظيفية.',
   '6.3 الدعم: المجلس والإدارة العليا يمكّنان الوظيفة ويمنعان تقييدها.',
   '7.1 الاستقلالية التنظيمية: تقرير وظيفي إلى المجلس.',
   '12 و8.4: الجودة والتقييم الخارجي جزء من الميثاق لا إضافة اختيارية.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار في هذا الموضوع',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['من يمنح التفويض؟','المجلس، بالتشاور مع الإدارة العليا والمدير التنفيذي للمراجعة (6.1)'],
   ['من يعتمد الميثاق؟','المجلس (6.2)'],
   ['إلى من يتقرر وظيفيًا؟','المجلس أو لجنة المراجعة (7.1)'],
   ['من يعزل المدير التنفيذي للمراجعة؟','المجلس (6.3 و7.1)'],
   ['ماذا لو قُيّد الوصول؟','توثيق القيد وإبلاغ المجلس فورًا (6.2 و11.2)'],
   ['ماذا لو نقصت الموارد؟','عرض الأثر على الخطة والمخاطر غير المغطاة على المجلس (8.2)'],
   ['هل يمكن للمراجع تصميم ضابط وتقييمه؟','لا — تضارب أدوار، يُعالج بنقل التصميم إلى الإدارة (7.1 و2.2)'],
   ['ما الفرق بين الاستقلالية والموضوعية؟','الأولى موقع تنظيمي، الثانية حالة ذهنية فردية (7.1 و2.1)']]},
]

ar['mcq'] = [
 {'q':'أي العبارات يصف بدقة بيان غرض المراجعة الداخلية في المعايير العالمية السارية؟',
  'opts':['كشف الأخطاء والغش في القوائم المالية',
          'تعزيز قدرة المنشأة على خلق القيمة وحمايتها واستدامتها',
          'ضمان الالتزام بالأنظمة أمام الجهات التنظيمية',
          'مساعدة الإدارة التنفيذية في تنفيذ الضوابط الرقابية'],
  'a':1,
  'why':'بيان الغرض يضع الوظيفة في خدمة خلق القيمة وحمايتها واستدامتها عبر تأكيد مستقل قائم على المخاطر ومشورة وبصيرة واستشراف. الخيار (د) يصف عمل الخط الأول، وهو ما يهدد الاستقلالية.'},
 {'q':'مدير تنفيذي للمراجعة الداخلية رُفع إليه ميثاق قديم موقّع من الرئيس التنفيذي فقط. ما الإجراء الأول الصحيح؟',
  'opts':['الاستمرار بالعمل بالميثاق لحين إعداد ميثاق جديد',
          'إعداد ميثاق محدّث ورفعه للمجلس للاعتماد',
          'طلب موافقة المدير المالي على الميثاق الجديد',
          'اعتماد الميثاق من الإدارة العليا ثم إبلاغ المجلس'],
  'a':1,
  'why':'المعيار 6.2 يطلب اعتماد الميثاق من المجلس. الميثاق الموقّع من الإدارة التنفيذية لا يمنح تفويضًا صحيحًا، والإجراء الأول هو إعداد الميثاق ورفعه للجهة التي تملك الاعتماد.'},
 {'q':'شركة تجعل وظيفة المراجعة الداخلية تُعدّ تقارير الامتثال التنظيمي الدورية للجهة الرقابية. ما التصنيف الأدق لهذا الوضع؟',
  'opts':['خدمة استشارية مشروعة ضمن الميثاق',
          'خدمة تأكيد إضافية لا تؤثر على الاستقلالية',
          'انتقال للوظيفة إلى مسؤوليات الخط الأول أو الثاني بما يهدد الموضوعية',
          'عمل مقبول إذا كانت التقارير تُراجع من المدير المالي'],
  'a':2,
  'why':'إعداد تقارير الامتثال وتشغيل الضوابط عمل تنفيذي (خط أول/ثانٍ). تولّي الوظيفة له يحوّلها من مقدّم تأكيد مستقل إلى منفّذ، ويخلق مراجعة ذاتية عند تقييم هذا العمل لاحقًا.'},
 {'q':'أي مما يلي لا يُعد شرطًا لاعتبار وظيفة المراجعة الداخلية فعّالة؟',
  'opts':['الوصول غير المقيّد إلى السجلات والأنظمة',
          'الموارد الكافية لتغطية الخطة المعتمدة',
          'أن تكون الوظيفة مسؤولة عن تنفيذ خطط التصحيح',
          'دعم فعلي من المجلس والإدارة العليا'],
  'a':2,
  'why':'تنفيذ خطط التصحيح مسؤولية الإدارة التنفيذية. المراجع الداخلي يتابع التنفيذ ويقيّمه، لكنه لا ينفّذه، وإلا فقد موضوعيته عند تقييم عمله.'},
 {'q':'في منشأة، خط التقرير الوظيفي للمراجعة الداخلية إلى لجنة المراجعة، والإداري إلى الرئيس التنفيذي الذي يوافق على الميزانية. ما أخطر ما في هذا الترتيب؟',
  'opts':['لا خطر، لأنه ترتيب شائع',
          'أن الرئيس التنفيذي يستطيع التأثير على الموارد دون قرار من المجلس',
          'أن لجنة المراجعة ستحصل على تقارير أقل تفصيلًا',
          'أن المدقق الخارجي سيرفض الاعتماد على عمل المراجعة الداخلية'],
  'a':1,
  'why':'الخط الإداري يخص الميزانية والموارد، وهي نقطة ضغط فعلية. الخطر أن يُقيَّد النطاق أو تُقصّ الموارد بقرار إداري بلا إشراف من المجلس، وهذا ما تعالجه المعايير 8.2 و6.3 بإشراف المجلس على الموارد.'},
 {'q':'أي بند من بنود الميثاق يُخالف أكثر مما يُخالف في الممارسة العملية؟',
  'opts':['بند الغرض والرسالة',
          'بند الالتزام بالمعايير العالمية',
          'بند حق الوصول غير المقيّد للأشخاص والسجلات والأنظمة',
          'بند دور المدير التنفيذي للمراجعة'],
  'a':2,
  'why':'حق الوصول هو البند الذي يُقيَّد عمليًا بحجج السرية أو ملكية النظام أو وجود طرف خارجي. الميثاق يمنح الوصول صراحةً، وأي قيد يُوثّق ويُبلَّغ للمجلس.'},
 {'q':'حسب المعايير، من يعتمد الخطة السنوية القائمة على المخاطر؟',
  'opts':['الرئيس التنفيذي','المدير المالي','المجلس','مدير إدارة المخاطر'],
  'a':2,
  'why':'المعيار 9.4 يجعل اعتماد الخطة من المجلس. الإدارة التنفيذية تُستشار وتُبلَّغ، لكن الاعتماد للمجلس، وهذا ما يحمي النطاق من التقلص الإداري.'},
 {'q':'قبل طلب مراجع إضافي، ما أفضل ما يقدمه المدير التنفيذي للمراجعة للمجلس؟',
  'opts':['قائمة بشكاوى فريق المراجعة من كثرة العمل',
          'تحليل يوضح الساعات المتاحة مقابل حجم العمل، ونسبة التغطية، والمخاطر غير المغطاة',
          'طلب زيادة الميزانية بنسبة ثابتة',
          'خطة مختصرة تُنجز بما هو متاح دون شرح'],
  'a':1,
  'why':'قرار الموارد قرار مجلس، ويحتاج أساسًا موضوعيًا: الساعات المتاحة، حجم العمل المطلوب، نسبة التغطية، وأثر الفجوة على المخاطر. هذا ما يجعل القرار قابلًا للاعتماد والمساءلة.'},
]

en = {}
en['title'] = 'The purpose of internal auditing, its mandate and its charter'
en['sub'] = ('Part 1 · Section A (Foundations of Internal Auditing) — the purpose statement and definition, '
             'the mandate, the charter elements the standards require, and the roles of the board, senior management '
             'and the chief audit executive under Standards 6.1, 6.2 and 6.3.')

en['tree'] = [
 {'t': 'Purpose of Internal Auditing', 'kids': [
   'Strengthen the organization’s ability to create, protect and sustain value',
   'Independent, risk-based assurance plus advice, insight and foresight',
   'Serves the board and senior management, not management alone']},
 {'t': 'Definition of internal auditing', 'kids': [
   'An assurance and advisory service',
   'Independent and objective',
   'A systematic, disciplined approach',
   'Evaluates and improves governance, risk management and control']},
 {'t': 'Mandate — Standard 6.1', 'kids': [
   'Authority, role and responsibilities',
   'Granted by the board',
   'Documented in the charter']},
 {'t': 'Charter — Standard 6.2', 'kids': [
   'Purpose and commitment to the Standards',
   'Scope, authority and access',
   'Position and reporting lines',
   'CAE role and board oversight',
   'Assurance and advisory services']},
 {'t': 'Conditions for effectiveness', 'kids': [
   'Organizational independence and objectivity',
   'Competency and sufficient resources',
   'Unrestricted access to people and information',
   'Board and senior management support',
   'Documented methodologies and a quality programme']},
 {'t': 'Who does what', 'kids': [
   'Board: approves charter and plan, protects independence, appoints the CAE',
   'Senior management: support, access, resources, response to findings',
   'CAE: delivers the mandate, communicates results, reports impairments']},
]

en_s1 = [
 {'type':'p','t':'Internal auditing is not an internal police force, and it is not a second external audit. It is a function positioned independently of executive management that gives the board and senior management objective assurance that governance, risk management and control actually work, and adds insight and foresight: where the organization is exposed before the loss happens, which control is missing, and which decision needs a second look.'},
 {'type':'p','t':'The 2025 Global Internal Audit Standards put the idea in one sentence: internal auditing strengthens the organization’s ability to create, protect and sustain value by providing the board and management with independent, risk-based and objective assurance, advice, insight and foresight. Any exam question asking for the purpose of internal auditing is not looking for “detecting errors”; it is looking for creating, protecting and sustaining value.'},
 {'type':'p','t':'Authority does not come from executive management, from the CFO or from the external auditor. It comes from the board, is written into the charter, and is exercised through a functional reporting line to the board or audit committee. That three-step chain (board grants, charter documents, functional line protects) is what Section A tests most: who approves, who removes the CAE, what the charter must contain, and what the CAE does when access is restricted.'},
 {'type':'note','t':'Rule for the whole topic: without a written charter approved by the board there is no conforming internal audit function, even if work is being done and reports are being issued. Working without a documented mandate is a design deficiency, not a paperwork gap.'},
]

en_s2 = [
 {'type':'h','t':'1) The purpose statement and the definition'},
 {'type':'p','t':'The classic definition: internal auditing is an independent, objective assurance and advisory service designed to add value and improve an organization’s operations. It helps the organization accomplish its objectives by bringing a systematic, disciplined approach to evaluate and improve the effectiveness of governance, risk management and control processes. Four elements are tested literally: independence, objectivity, the combination of assurance and advisory work, and the systematic disciplined approach.'},
 {'type':'p','t':'Independence is organizational: where the function sits and to whom it reports. Objectivity is personal and behavioural: a state of mind for each auditor, tested by four words, “no subordination of judgement”. A function can be organizationally independent while an individual auditor is not objective, for example by auditing a control they designed. The reverse is also possible.'},
 {'type':'h','t':'2) Conditions for an effective internal audit function'},
 {'type':'ul','items':[
   'A board-approved mandate documented in a current charter.',
   'Organizational independence: a functional reporting line to the board, with an administrative line that carries no authority over the work.',
   'Sufficient resources: people, skills, budget and tools matched to a risk-based plan.',
   'Unrestricted access to people, records, systems and property, including systems run by third parties.',
   'Competency: qualifications, experience, certification and continuing development (Standards 3.1 and 3.2).',
   'Real support from the board and senior management (Standard 6.3): resources, access and response to findings.',
   'Documented methodologies and a quality improvement programme (Standards 9.3 and 12).']},
 {'type':'h','t':'3) The mandate: who grants it and what it covers (Standard 6.1)'},
 {'type':'p','t':'The mandate is the authority, role and responsibilities given to the internal audit function. Standard 6.1 requires the board, in consultation with senior management and the CAE, to define the function’s purpose, the authority it holds and the responsibilities it carries, and to document them in the charter. Practically, the mandate answers two questions: what may we audit, and how far may we reach into information and people?'},
 {'type':'p','t':'A precise exam point: the mandate never includes executive authority. The internal auditor does not sign off decisions, approve payments, or design a control and then attest that it works. Doing so moves the function into the first or second line and impairs independence.'},
 {'type':'h','t':'4) The charter: required elements (Standard 6.2)'},
 {'type':'p','t':'The charter is a formal document approved by the board and reviewed periodically, in practice annually or whenever something material changes. Standard 6.2 sets out what it must contain. The table groups the elements in a form worth memorising.'},
 {'type':'table','title':'Charter elements required by Standard 6.2 and what each one does',
  'head':['Element','What the charter must say','Why the exam cares'],
  'rows':[
   ['Purpose and mission','The purpose of internal auditing inside the organization','What is the first element of a charter?'],
   ['Commitment to the Standards','Explicit commitment to the Global Internal Audit Standards','Without it, no claim of conformance'],
   ['Mandate','The authority, role and responsibilities granted','The source of the function’s legitimacy'],
   ['Scope','Governance, risk management and control across activities and systems','May we audit this activity?'],
   ['Access','Unrestricted access to people, records, systems and property','The most frequently breached element'],
   ['Position and reporting','Functional line to the board, administrative line to senior management','Protects independence'],
   ['CAE role','Responsibility for the function, its reporting and its risk assessment','Who represents the function to the board'],
   ['Services','Assurance and advisory services and their limits','Prevents drift into consulting'],
   ['Quality','Commitment to the quality programme and external assessment','Standards 8.4 and 12'],
   ['Oversight','The board’s oversight of the function','Who protects independence in a dispute']]},
 {'type':'h','t':'5) Roles of the board, senior management and the CAE (Standard 6.3)'},
 {'type':'table','title':'Who does what',
  'head':['Party','Core responsibilities'],
  'rows':[
   ['Board / audit committee','Approve the charter, approve the risk-based plan, receive and discuss results, protect independence, appoint and remove the CAE, oversee quality'],
   ['Senior management','Provide resources and access, support the function with other departments, respond to action plans, stay out of scope and conclusions'],
   ['CAE','Run the function under the charter and Standards, build the plan, communicate results, report impairments of independence, resources or access immediately, escalate non-response to the board'],
   ['External auditor','An independent assurance provider from outside; coordinate and rely on its work only after assessing competence (Standard 9.5); it does not replace internal audit']]},
 {'type':'h','t':'6) Functional versus administrative reporting'},
 {'type':'p','t':'The functional line covers the function’s authority: approving the charter and plan, appointing and removing the CAE, evaluating performance, and hearing the CAE directly. The administrative line covers day-to-day running: budget, leave approval, email, system access. The practical risk is that the administrative line becomes real authority: a CFO who approves the audit budget and receives the reports can constrain scope without a formal decision.'},
 {'type':'h','t':'7) What breaks effectiveness in practice'},
 {'type':'ul','items':[
   'A charter never updated after a structural change or a new business line.',
   'A functional reporting line to the CFO or to the compliance manager.',
   'A budget approved by executive management without the board’s knowledge.',
   'Access blocked to a system or a third party under a commercial-confidentiality argument.',
   'Drift into first-line work: operating controls, producing routine management reports, or executing corrective actions.',
   'No quality programme and no external assessment every five years.']},
]

en_s3 = [
 {'type':'p','t':'Application questions hand you a scenario with a broken authority or mandate and ask for the first correct action. The rule: the first action is always to document the issue and escalate it to the level that holds the authority, the board or audit committee, not to smooth the relationship with executive management at the expense of the Standards.'},
 {'type':'table','title':'Signs of a healthy function versus warning signs',
  'head':['Healthy','Warning'],
  'rows':[
   ['Charter approved by the board and reviewed within 12 months','No charter, or one signed by the CFO'],
   ['Functional line to the audit committee','Functional line to the CFO or compliance'],
   ['Plan approved by the board before the year starts','Plan approved by the CEO and reported to the board'],
   ['Standing access to systems and records','Access requested from management for each engagement'],
   ['Every scope limitation reported to the board','Limitations accepted “temporarily” without reporting'],
   ['Budget sufficient for the plan','The plan is trimmed to fit the budget with no board decision']]},
 {'type':'p','t':'The charter is reviewed when leadership changes (a new CAE or a new board), when the organization’s structure or activities change, when advisory work expands, or when regulatory requirements change. The review is not a rewrite every year, but evidence that it happened and that the board approved it.'},
 {'type':'p','t':'When resources fall short, the answer is not a silent reduction in scope. The CAE documents the effect on the plan (hours, uncovered risks, longer audit cycles) and puts it to the board to decide: more resources, co-sourcing, or a formal acceptance of coverage risk. The decision belongs to the board; the reporting duty belongs to the CAE.'},
]

en_s4 = [
 {'type':'p','t':'“Al-Wafra Distribution”: six branches, SAR 480 million in revenue, four internal auditors, and a newly appointed CAE. This is what the CAE found on arrival.'},
 {'type':'table','title':'The position the new CAE inherited',
  'head':['Item','Position','Assessment against the Standards'],
  'rows':[
   ['Charter','Last updated 2016, signed by the CEO only','Breach of 6.2: no board approval'],
   ['Functional reporting','To the CFO','Breach of 7.1: organizational independence'],
   ['System access','Read-only access to the procurement system, by prior permission','Breach of 6.2: restricted access'],
   ['Annual plan','Approved by the CEO and sent to the board for information','Breach of 9.4: plan is board-approved'],
   ['Services','60% of team time spent producing regulatory compliance reports','Risk of drift into the first line'],
   ['Quality','No internal or external assessment','Breach of 8.4 and 12']]},
 {'type':'p','t':'The resource calculation comes before any request, because a resource request without numbers does not get approved:'},
 {'type':'calc','title':'Available engagement hours against the work required',
  'lines':[
   ['4 auditors × 1,700 hours a year','6,800 hours'],
   ['Less leave and training (12%)','− 816 hours'],
   ['Net available','5,984 hours'],
   ['Less administration, supervision and methodology (15% of net)','− 898 hours'],
   ['Hours actually available for engagements','5,086 hours'],
   ['Estimated hours to cover the whole universe once','9,200 hours'],
   ['Annual coverage','55%'],
   ['Resulting audit cycle (9,200 ÷ 5,086)','≈ 1.8 years']]},
 {'type':'p','t':'Read it plainly: 55% coverage means some high risks are audited only every 22 months, longer than the annual cycle the board assumes. The first fix is not “work faster” but re-prioritising: focus the plan on the highest risks, remove the work that has drifted into the first line, then present the gap to the board with a clear decision: one additional auditor (about SAR 480,000 a year), co-sourcing for the IT audit, or formal acceptance of the coverage risk.'},
 {'type':'p','t':'The correct sequence: (1) document the gaps against the Standards by number, (2) draft a new charter covering access and functional reporting, (3) put it to the board with a risk-based plan, (4) settle the functional reporting line, (5) present the resource decision. The common exam mistake is starting with the plan alongside executive management before the charter is board-approved.'},
 {'type':'note','t':'Every number in the case can be worked on a calculator, deliberately. CIA questions rarely need heavy formulas; they need you to read a number and make a decision with it.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Purpose of internal auditing = strengthen the ability to create, protect and sustain value, not detect errors only.',
   'Definition: assurance + advisory, independent + objective, systematic approach, evaluating governance, risk and control.',
   'Authority comes from the board, is documented in the charter, and is exercised through a functional reporting line.',
   'Charter: purpose, commitment to the Standards, mandate, scope, access, position and reporting, CAE role, services, quality, oversight.',
   'Independence is organizational position; objectivity is a personal state of mind.',
   'Unrestricted access is a charter element, and restricting it is a breach, not an administrative arrangement.',
   'The annual plan is approved by the board, not by executive management.',
   'Resource shortfalls are reported to the board with quantified impact; they are never absorbed by quietly cutting scope.']},
 {'type':'note','t':'Common mistakes: treating a CEO signature as charter approval; assuming an administrative line to the CFO is acceptable “because it is only administrative”; turning the function into a regulatory-reporting unit; accepting scope limitations without telling the board.'},
]

en_s6 = [
 {'type':'p','t':'Internal auditing is an independent, objective assurance and advisory function that gives the board and management assurance, advice, insight and foresight. Its purpose is to strengthen the organization’s ability to create, protect and sustain value. Its authority comes from the board and is documented in the charter, protected by a functional reporting line to the board, real support from senior management, sufficient resources and unrestricted access.'},
 {'type':'ul','items':[
   'Purpose statement: create, protect and sustain value.',
   'Definition: assurance and advisory, independent and objective, systematic approach, evaluating governance, risk management and control.',
   '6.1 mandate: the board defines authority, role and responsibilities.',
   '6.2 charter: ten elements, the critical ones being scope, access and functional reporting.',
   '6.3 support: the board and senior management enable the function and prevent restriction.',
   '7.1 organizational independence: a functional line to the board.',
   '12 and 8.4: quality and external assessment are charter commitments, not optional extras.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules in this topic',
  'head':['Question','Rule'],
  'rows':[
   ['Who grants the mandate?','The board, in consultation with senior management and the CAE (6.1)'],
   ['Who approves the charter?','The board (6.2)'],
   ['Who does the function report to functionally?','The board or audit committee (7.1)'],
   ['Who removes the CAE?','The board (6.3 and 7.1)'],
   ['What if access is restricted?','Document the restriction and report it to the board immediately (6.2 and 11.2)'],
   ['What if resources fall short?','Present the impact on the plan and uncovered risks to the board (8.2)'],
   ['May an auditor design a control and assess it?','No: a role conflict; design belongs to management (7.1 and 2.2)'],
   ['Independence versus objectivity?','The first is position; the second is an individual state of mind (7.1 and 2.1)']]},
]

en['mcq'] = [
 {'q':'Which statement best describes the purpose of internal auditing under the current Global Internal Audit Standards?',
  'opts':['Detecting errors and fraud in the financial statements',
          'Strengthening the organization’s ability to create, protect and sustain value',
          'Guaranteeing regulatory compliance to the supervisor',
          'Helping executive management operate the control environment'],
  'a':1,
  'why':'The purpose statement places the function at value creation, protection and sustainability through independent risk-based assurance, advice, insight and foresight. Option D describes first-line work, which impairs independence.'},
 {'q':'A CAE inherits a charter last updated in 2016 and signed only by the CEO. What is the first correct action?',
  'opts':['Keep working under the existing charter until a new one is ready',
          'Draft an updated charter and submit it to the board for approval',
          'Obtain the CFO’s approval of the new charter',
          'Have senior management approve it and then inform the board'],
  'a':1,
  'why':'Standard 6.2 requires board approval. A charter signed by executive management does not confer a valid mandate, so the first action is to draft it and put it to the body that can approve it.'},
 {'q':'An internal audit function prepares the periodic regulatory compliance reports submitted to the supervisor. What is the most accurate classification?',
  'opts':['A legitimate advisory service under the charter',
          'An additional assurance service with no effect on independence',
          'A shift into first- or second-line responsibilities that impairs objectivity',
          'Acceptable if the CFO reviews the reports'],
  'a':2,
  'why':'Preparing compliance reports and operating controls is executive work. Taking it on turns the function from independent assurer into operator and creates a self-review threat when that work is later assessed.'},
 {'q':'Which of the following is NOT a condition for an effective internal audit function?',
  'opts':['Unrestricted access to records and systems',
          'Resources sufficient for the approved plan',
          'Responsibility for implementing corrective action plans',
          'Real support from the board and senior management'],
  'a':2,
  'why':'Implementing corrective actions is management’s job. Internal audit follows up and assesses implementation; performing it would impair objectivity when the work is later evaluated.'},
 {'q':'The functional line runs to the audit committee while the administrative line runs to the CEO, who approves the budget. What is the main risk?',
  'opts':['None, because this is a common arrangement',
          'The CEO can influence resources without a board decision',
          'The audit committee will receive less detailed reports',
          'The external auditor will refuse to rely on internal audit'],
  'a':1,
  'why':'The administrative line carries the budget and therefore real leverage. The risk is that scope is trimmed or resources cut administratively without board oversight, which Standards 6.3 and 8.2 address.'},
 {'q':'Which charter element is breached most often in practice?',
  'opts':['The purpose and mission statement',
          'The commitment to the Global Internal Audit Standards',
          'Unrestricted access to people, records, systems and property',
          'The CAE role description'],
  'a':2,
  'why':'Access is the element most often restricted, on grounds of confidentiality, system ownership or a third-party arrangement. The charter grants access explicitly and any restriction must be documented and reported.'},
 {'q':'Under the Standards, who approves the annual risk-based internal audit plan?',
  'opts':['The CEO','The CFO','The board','The risk management director'],
  'a':2,
  'why':'Standard 9.4 places plan approval with the board. Executive management is consulted and informed, which is what protects scope from administrative erosion.'},
 {'q':'Before asking for an additional auditor, what should the CAE present to the board?',
  'opts':['A list of team complaints about workload',
          'An analysis of available hours against required hours, coverage percentage and uncovered risks',
          'A request for a fixed percentage budget increase',
          'A shortened plan delivered with existing resources, unexplained'],
  'a':1,
  'why':'Resource decisions belong to the board and need an objective basis: hours available, work required, coverage and the risk effect of the gap. That makes the decision approvable and accountable.'},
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

d = {'slug':'c1-01',
     'crumb_ar':'الجزء الأول · القسم أ · الموضوع ١',
     'crumb_en':'Part 1 · Section A · Topic 1',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,
     'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-01.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
