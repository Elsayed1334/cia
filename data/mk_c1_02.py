# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'خدمات التأكيد وخدمات الاستشارات'
ar['sub'] = ('الجزء الأول · القسم أ (طبيعة المراجعة الداخلية) — الفرق بين التأكيد والاستشارات، '
             'التأكيد المحدود مقابل المعقول، أنواع خدمات التأكيد وأنواع الخدمات الاستشارية، '
             'وكيف يُحدَّد نطاق الاستشارة دون أن تفقد الوظيفة استقلاليتها.')

ar['tree'] = [
 {'t': 'خدمات التأكيد (Assurance)', 'kids': [
   'تقييم موضوعي لدليل مقابل معايير محددة',
   'ينتج استنتاجًا أو رأيًا يرفع الثقة للمجلس والإدارة',
   'قد تكون معقولة أو محدودة',
   'أمثلة: تقييم المخاطر والرقابة، الامتثال، أمن المعلومات، الأداء والجودة، الثقافة، تقارير الإدارة']},
 {'t': 'خدمات الاستشارات (Advisory)', 'kids': [
   'عمل استشاري يضيف قيمة دون تقديم تأكيد مستقل',
   'طبيعتها ونطاقها يُتفق عليهما مع العميل',
   'أمثلة: تدريب على المخاطر والرقابة، المشاركة في تصميم الأنظمة، العناية الواجبة، المقارنات المرجعية، خرائط العمليات']},
 {'t': 'التأكيد المحدود مقابل المعقول', 'kids': [
   'المعقول: دليل أكثر واختبارات أوسع واستنتاج إيجابي',
   'المحدود: إجراءات أقل واستنتاج سلبي (لم نلاحظ ما يخالف)',
   'الفرق في درجة الثقة لا في نوع المعايير']},
 {'t': 'حدود الدور', 'kids': [
   'الاستشارة لا تعني تولّي التنفيذ',
   'لا تصميم ضابط ثم تقييمه',
   'الإدارة تبقى صاحبة القرار والمسؤولية',
   'تسجيل الأدوار والضمانات قبل البدء']},
 {'t': 'قرار: تأكيد أم استشارة؟', 'kids': [
   'هل المطلوب رأي مستقل مقابل معايير؟ ← تأكيد',
   'هل المطلوب مساعدة في تحسين دون رأي؟ ← استشارة',
   'هل يخلق العمل مراجعة ذاتية؟ ← رفض أو ضمانات',
   'هل يخرج عن الميثاق؟ ← اعتماد المجلس أولًا']},
]

s1 = [
 {'type':'p','t':'المراجعة الداخلية تقدم نوعين من الخدمة، والفرق بينهما هو الفرق بين «أشهد» و«أساعد». في التأكيد، المراجع يقارن وضعًا قائمًا بمعايير محددة، ويجمع دليلًا كافيًا ومناسبًا، ويصدر استنتاجًا يرفع ثقة المجلس والإدارة. في الاستشارة، يقدم خبرة ومشورة لتحسين عملية أو نظام، دون أن يصدر رأي تأكيد مستقل على العمل نفسه.'},
 {'type':'p','t':'الخطأ الذي يخلط الدارس في الامتحان: الظن أن الاستشارة «أقل شأنًا» أو أنها ممنوعة. المعايير تسمح بها صراحةً، لكن بشرطين: أن تُحدَّد طبيعتها ونطاقها بوضوح، وألا تتحول إلى مسؤولية تنفيذية. المراجع الذي يدير مشروع نظام ثم يشهد بأن ضوابط النظام فعّالة يراجع عمله بنفسه، وهذا ضرر مباشر على الموضوعية.'},
 {'type':'note','t':'القاعدة العملية: التأكيد ينتهي باستنتاج، والاستشارة تنتهي بمساعدة. اللحظة التي يوقّع فيها المراجع على قرار تنفيذي، تخرج الخدمة من نطاق المراجعة الداخلية.'},
]

s2 = [
 {'type':'h','t':'١) تعريف خدمة التأكيد وعناصرها'},
 {'type':'p','t':'خدمة التأكيد تقييم موضوعي يقدمه المراجع الداخلي لدليل مقابل معايير محددة، بهدف رفع درجة الثقة لدى المستخدمين المعنيين. ثلاثة عناصر: طرف مسؤول (الإدارة)، ومعايير تقييم، ودليل كافٍ ومناسب. لو غاب أي عنصر، لا تصبح الخدمة تأكيدًا.'},
 {'type':'p','t':'درجة التأكيد نوعان. التأكيد المعقول يتطلب إجراءات أوسع ودليلًا أكثر، ويُصاغ باستنتاج إيجابي: «الضوابط مصممة وتعمل بفعالية». التأكيد المحدود يعتمد إجراءات أقل، ويُصاغ باستنتاج سلبي: «لم نلاحظ ما يخالف المعايير». الفرق في كمية الدليل ودرجة الثقة، لا في نوع المعايير ولا في استقلالية الفريق.'},
 {'type':'h','t':'٢) أنواع خدمات التأكيد التي تقدمها المراجعة الداخلية'},
 {'type':'table','title':'أنواع التأكيد وما يراجعه كل نوع',
  'head':['النوع','ما يراجعه','مثال على مخرج'],
  'rows':[
   ['تقييم المخاطر والرقابة','تصميم وفعالية الضوابط في عملية أو وحدة','تقرير عن فجوات ضوابط المشتريات'],
   ['الامتثال التعاقدي ومراجعة الأطراف الخارجية','التزام المورد أو الشريك بشروط العقد ومستوى الخدمة','تقدير غرامات مستوى الخدمة'],
   ['أمن المعلومات والخصوصية','ضوابط الوصول والتشفير والاستجابة للحوادث وحماية البيانات','تقييم فجوات مقابل ضوابط معتمدة'],
   ['الأداء والجودة','كفاءة العمليات وتحقيق الأهداف وجودة المخرجات','قياس فجوة الأداء مقابل مؤشرات'],
   ['التشغيلية والمالية والامتثال التنظيمي','دقة الأرقام، الالتزام بالسياسات، المتطلبات النظامية','تقرير امتثال مع ملاحظات'],
   ['ثقافة المنشأة','السلوكيات وتطابقها مع القيم وسياسات الأخلاق','مؤشرات ثقافة وملاحظات سلوكية'],
   ['عملية إعداد التقارير الإدارية','دقة واكتمال ما يصل للمجلس والإدارة','تقييم جودة لوحة المؤشرات']]},
 {'type':'h','t':'٣) أنواع الخدمات الاستشارية'},
 {'type':'table','title':'الاستشارات الشائعة وحدودها',
  'head':['الخدمة','ما يقدمه المراجع','الحد الذي يجب ألا يُتجاوز'],
  'rows':[
   ['تدريب على المخاطر والرقابة','ورش ومحتوى تدريبي للإدارات','لا يشهد لاحقًا بأن ما درّبه يعمل'],
   ['المشاركة في تصميم الأنظمة','مراجعة متطلبات الرقابة قبل التنفيذ','لا يتولى إدارة المشروع ولا اعتماد التصميم'],
   ['العناية الواجبة','تقييم مخاطر ورقابة الطرف المستهدف','لا تفاوض تجاري ولا قرار استثمار'],
   ['دعم خصوصية البيانات','مراجعة السياسات وضوابط الخصوصية','لا يصبح المسؤول التنفيذي عن الخصوصية'],
   ['المقارنات المرجعية','مقارنة الممارسات بممارسات السوق','لا تنفيذ إصلاح بدلًا عن الإدارة'],
   ['تقييم الضوابط الداخلية','ورش تقييم ذاتي وتسهيل','لا يملك قرار قبول المخاطر'],
   ['رسم خرائط العمليات','توثيق التدفق ونقاط الخطر','لا يعتمد الخريطة كقرار إداري ملزم']]},
 {'type':'h','t':'٤) كيف يُحدَّد نطاق الخدمة الاستشارية'},
 {'type':'ul','items':[
   'الغرض: ما القيمة المطلوبة، ومن صاحب القرار.',
   'النطاق: الأنظمة والعمليات والفترة المشمولة، وما هو خارجها صراحةً.',
   'المسؤوليات: من يملك القرار، ومن ينفّذ، وأين يقف المراجع.',
   'المخرجات: تقرير، ورشة، خريطة، أم رأي غير رسمي.',
   'الموارد: الساعات المخصصة وأثرها على خطة التأكيد.',
   'الضمانات: مراجعة مستقلة للمخرجات، إفصاح للمجلس، وحد زمني للدور.']},
 {'type':'h','t':'٥) مخاطر تحول الاستشارة إلى تهديد للاستقلالية'},
 {'type':'p','t':'ثلاثة مخاطر تتكرر: (١) مراجعة ذاتية — يصمم ثم يقيّم. (٢) مناصرة — يتبنى قرار الإدارة ثم يدافع عنه أمام المجلس. (٣) اعتماد مفرط — يصبح «مستشار الإدارة» فيفقد القدرة على إبلاغ المجلس بما لا يرضي الإدارة. الضمانات: نقل التصميم إلى الإدارة، مراجعة المخرجات بمراجع آخر، والإفصاح للمجلس عن طبيعة الدور ومدته.'},
]

s3 = [
 {'type':'p','t':'في الامتحان يُعطى طلب من الإدارة، والمطلوب تصنيفه والقرار. الترتيب: (١) هل المطلوب رأي مقابل معايير؟ تأكيد. (٢) هل المطلوب مساعدة بلا رأي؟ استشارة. (٣) هل يخلق العمل مراجعة ذاتية أو مناصرة؟ ضمانات أو رفض. (٤) هل يخرج عن الميثاق أو يستهلك موارد الخطة؟ اعتماد المجلس أولًا.'},
 {'type':'table','title':'مقارنة سريعة',
  'head':['الوجه','التأكيد','الاستشارات'],
  'rows':[
   ['المخرج','استنتاج أو رأي','مشورة أو مخرج مساعد'],
   ['المعايير','محددة مسبقًا','يُتفق عليها حسب الطلب'],
   ['الدليل','كافٍ ومناسب','بقدر ما تحتاجه المشورة'],
   ['المسؤولية عن التنفيذ','الإدارة','الإدارة'],
   ['الإفصاح للمجلس','إلزامي','إلزامي عند الأثر على الاستقلالية'],
   ['الخطر الأساسي','دليل غير كافٍ','مراجعة ذاتية ومناصرة']]},
 {'type':'p','t':'قيد عملي مهم: كثير من الوظائف تضع سقفًا للوقت الاستشاري (مثل ١٠–٢٠٪ من الساعات) وتوثّق التجاوز. السقف ليس معيارًا في المعايير، لكنه ضابط إداري يحمي قدرة الوظيفة على الوفاء بخطة التأكيد، ويُعرض على المجلس عند الحاجة.'},
]

s4 = [
 {'type':'p','t':'شركة صناعية، مدير تقنية المعلومات طلب من المراجعة الداخلية ثلاثة أشياء في اجتماع واحد: (١) أن يقود فريق المراجعة تنفيذ نظام ERP جديد، (٢) أن يدرب رؤساء الأقسام على ضوابط الصرف، (٣) أن يشهد للمجلس أن ضوابط النظام الجديد فعّالة بعد التشغيل.'},
 {'type':'table','title':'الطلب والقرار والسبب',
  'head':['الطلب','التصنيف','القرار الصحيح'],
  'rows':[
   ['قيادة تنفيذ النظام','عمل تنفيذي (خط أول)','رفض القيادة؛ يمكن تقديم مراجعة متطلبات الرقابة كمشورة موثقة'],
   ['تدريب رؤساء الأقسام','استشارة مشروعة','قبول بضمانات: توثيق الدور، وعدم الشهادة لاحقًا على ما دُرّب عليه'],
   ['الشهادة بفعالية الضوابط بعد التشغيل','تأكيد','قبول فقط إذا لم يكن الفريق مصممًا أو منفذًا؛ وإلا يُسند التقييم لفريق آخر أو تُفصح الوظيفة عن التهديد']]},
 {'type':'calc','title':'أثر القرار على موارد الخطة',
  'lines':[
   ['ساعات الخطة السنوية المعتمدة','٥٬٠٨٦ ساعة'],
   ['طلب التنفيذ الكامل للنظام (تقدير)','١٬٤٠٠ ساعة'],
   ['نسبة ما سيستهلكه من الخطة','٢٧٫٥٪'],
   ['طلب التدريب فقط','١٢٠ ساعة'],
   ['نسبة التدريب من الخطة','٢٫٤٪'],
   ['سقف الاستشارات المعتمد داخليًا (١٥٪)','٧٦٣ ساعة'],
   ['القرار','قبول التدريب، ورفض القيادة، وعرض مراجعة المتطلبات كمشورة محدودة']]},
 {'type':'p','t':'الصياغة الصحيحة للمجلس: «قبول قيادة التنفيذ يعني أن الفريق سيراجع عمله بعد ستة أشهر، وهذا يهدد موضوعيته ويستهلك ٢٧٪ من خطة التأكيد. نقترح: مراجعة متطلبات الرقابة قبل التنفيذ (٦٠ ساعة)، ثم تقييم مستقل بعد التشغيل يقوم به فريق لم يشارك في التصميم».'},
 {'type':'note','t':'لاحظ أن الرفض ليس رفضًا للتعاون. الرفض هنا محدد ومصحوب ببديل يخدم الإدارة ويحمي الوظيفة، وهذا هو الجواب الذي تريده أسئلة «أفضل إجراء».'},
]

s5 = [
 {'type':'ul','items':[
   'التأكيد = استنتاج مقابل معايير. الاستشارة = مساعدة بلا رأي مستقل.',
   'المعقول: دليل أوسع واستنتاج إيجابي. المحدود: إجراءات أقل واستنتاج سلبي.',
   'أنواع التأكيد السبعة تُحفظ كقائمة: مخاطر ورقابة، تعاقدي وأطراف خارجية، أمن معلومات وخصوصية، أداء وجودة، تشغيلي ومالي وامتثال، ثقافة، تقارير إدارية.',
   'أنواع الاستشارات: تدريب، تصميم أنظمة، عناية واجبة، خصوصية، مقارنات مرجعية، تقييم ضوابط، خرائط عمليات.',
   'نطاق الاستشارة: غرض، نطاق، مسؤوليات، مخرجات، موارد، ضمانات.',
   'ثلاثة تهديدات: مراجعة ذاتية، مناصرة، اعتماد مفرط.',
   'الضمانات: نقل التصميم، مراجعة بمراجع آخر، إفصاح للمجلس.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار كل طلب إداري استشارة مشروعة؛ الظن أن الإفصاح يكفي لعلاج مراجعة ذاتية كاملة؛ قبول قيادة مشروع ثم الشهادة عليه؛ ونسيان أثر الاستشارات على ساعات خطة التأكيد.'},
]

s6 = [
 {'type':'p','t':'الوظيفة تقدم خدمتين: تأكيدًا يرفع الثقة باستنتاج مقابل معايير، واستشارات تضيف قيمة بلا رأي مستقل. التأكيد معقول أو محدود بحسب كمية الدليل. القرار الصحيح في كل طلب يعتمد على ثلاثة أسئلة: هل المطلوب رأي؟ هل سيخلق العمل مراجعة ذاتية؟ وما أثره على خطة التأكيد؟'},
 {'type':'ul','items':[
   'التأكيد: عناصر ثلاثة (طرف مسؤول، معايير، دليل).',
   'المعقول مقابل المحدود: كمية الدليل وصياغة الاستنتاج.',
   'الاستشارة مسموحة بشرط تحديد النطاق وبقاء المسؤولية التنفيذية للإدارة.',
   'المراجعة الذاتية والمناصرة والاعتماد المفرط أخطر ثلاثة تهديدات.',
   'الإفصاح للمجلس عن أي دور استشاري يؤثر على الاستقلالية.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل يقدم المراجع رأيًا؟','إن نعم: خدمة تأكيد، وتحتاج معايير ودليلًا كافيًا'],
   ['هل الإدارة هي من تقرر وتنفذ؟','إن نعم: استشارة، مع توثيق الحدود'],
   ['هل صمم الفريق ما سيقيّمه؟','إن نعم: مراجعة ذاتية — نقل التقييم أو الإفصاح'],
   ['هل الطلب يستهلك خطة التأكيد؟','يُعرض على المجلس قبل الالتزام'],
   ['هل الطلب خارج الميثاق؟','لا يُقبل قبل تعديل الميثاق واعتماده']]},
]

ar['mcq'] = [
 {'q':'أي مما يلي يميز خدمة التأكيد عن الخدمة الاستشارية؟',
  'opts':['التأكيد يُقدَّم للمجلس فقط',
          'التأكيد يصدر استنتاجًا موضوعيًا مقابل معايير محددة',
          'التأكيد لا يحتاج دليلًا إذا كان المراجع خبيرًا',
          'التأكيد يتطلب موافقة الإدارة على النتيجة'],
  'a':1,
  'why':'جوهر التأكيد هو استنتاج موضوعي مبني على دليل كافٍ ومناسب مقابل معايير. الخيار (د) يخالف الاستقلالية، و(ج) يخالف كفاية الدليل.'},
 {'q':'الفرق الجوهري بين التأكيد المعقول والمحدود هو:',
  'opts':['المعقول يصدره المدير التنفيذي للمراجعة والمحدود يصدره مراجع',
          'المعقول يعتمد دليلًا وإجراءات أوسع ويصاغ باستنتاج إيجابي',
          'المحدود يُستخدم فقط في مراجعة أمن المعلومات',
          'المحدود لا يحتاج معايير تقييم'],
  'a':1,
  'why':'النوعان يستخدمان نفس المعايير ويصدرهما الفريق نفسه؛ الفرق في كمية الدليل ودرجة الثقة وصياغة الاستنتاج (إيجابي مقابل سلبي).'},
 {'q':'مدير عمليات يطلب من المراجعة الداخلية إدارة مشروع لتطبيق نظام مخزون جديد. ما الإجراء الأنسب؟',
  'opts':['قبول الطلب لأنه يضيف قيمة',
          'رفض أي تعاون مع المشروع',
          'قبول مراجعة متطلبات الرقابة كمشورة، ورفض إدارة المشروع',
          'قبول الطلب بشرط الإفصاح للمجلس فقط'],
  'a':2,
  'why':'إدارة المشروع عمل تنفيذي يخلق مراجعة ذاتية عند تقييم النظام لاحقًا. الإفصاح لا يزيل التهديد؛ الحل هو تقديم المشورة على متطلبات الرقابة دون تولّي التنفيذ.'},
 {'q':'أي مما يلي ليس من أنواع خدمات التأكيد التي تقدمها المراجعة الداخلية؟',
  'opts':['مراجعة أمن المعلومات والخصوصية',
          'تقييم ثقافة المنشأة',
          'تصميم ضوابط الصرف وتنفيذها',
          'مراجعة عملية إعداد التقارير الإدارية'],
  'a':2,
  'why':'تصميم الضوابط وتنفيذها عمل إداري (خط أول). المراجعة الداخلية تقيّم التصميم والفعالية، ولا تتولى التنفيذ.'},
 {'q':'في خدمة استشارية، ما الذي يبقى مسؤولية الإدارة وليس المراجع الداخلي؟',
  'opts':['تحديد نطاق الخدمة',
          'القرار التنفيذي والمسؤولية عن النتيجة',
          'توثيق المخرجات',
          'الإفصاح عن الدور للمجلس'],
  'a':1,
  'why':'الاستشارة تنقل الخبرة لا المسؤولية. القرار والتنفيذ ونتيجتهما للإدارة، بينما يبقى على المراجع توثيق النطاق والمخرجات والإفصاح.'},
 {'q':'وظيفة مراجعة داخلية تخصص ٤٠٪ من ساعاتها لخدمات استشارية. ما الأخطر في ذلك؟',
  'opts':['ارتفاع تكلفة الوظيفة',
          'تآكل قدرة الوظيفة على الوفاء بخطة التأكيد وفقدان الإدراك المستقل',
          'زيادة عدد تقاريرها',
          'صعوبة تدريب الفريق'],
  'a':1,
  'why':'الوقت الاستشاري الكبير يقلّص تغطية التأكيد ويخلق اعتمادًا مفرطًا ومناصرة، فتضعف قدرة الوظيفة على تقديم رأي مستقل للمجلس.'},
 {'q':'طلب من المراجع الداخلي أن يشهد بفعالية ضوابط صمّمها بنفسه. ما التصنيف الصحيح؟',
  'opts':['تأكيد مقبول لأنه الأعلم بالتصميم',
          'استشارة مشروعة',
          'مراجعة ذاتية تهدد الموضوعية ويجب معالجتها بمراجع آخر أو الإفصاح',
          'تأكيد محدود لا يحتاج ضمانات'],
  'a':2,
  'why':'تقييم عمل صممه المراجع نفسه تهديد مراجعة ذاتية. المعالجة: إسناد التقييم لفريق آخر أو الإفصاح الكامل للمجلس عن التهديد والضمانات.'},
 {'q':'أي عبارة تصف نطاق الخدمة الاستشارية وصفًا صحيحًا؟',
  'opts':['يُترك مفتوحًا لتلبية احتياجات الإدارة',
          'يُحدَّد بالغرض والنطاق والمسؤوليات والمخرجات والموارد والضمانات',
          'يُحدَّد بعد إصدار المخرجات',
          'يُحدَّد من الإدارة وحدها دون المراجعة الداخلية'],
  'a':1,
  'why':'تحديد النطاق مقدَّمًا هو ما يمنع التوسع التدريجي وتحول الاستشارة إلى مسؤولية تنفيذية. الاتفاق يشمل الغرض والنطاق والمسؤوليات والمخرجات والموارد والضمانات.'},
]

en = {}
en['title'] = 'Assurance services and advisory services'
en['sub'] = ('Part 1 · Section A (Foundations of Internal Auditing) — assurance versus advisory work, limited versus '
             'reasonable assurance, the types of each service, and how to scope advisory work without losing independence.')

en['tree'] = [
 {'t': 'Assurance services', 'kids': [
   'An objective evaluation of evidence against criteria',
   'Produces a conclusion or opinion that raises confidence',
   'Reasonable or limited',
   'Risk and control, compliance, IT security, performance, culture, management reporting']},
 {'t': 'Advisory services', 'kids': [
   'Adds value without an independent assurance conclusion',
   'Nature and scope agreed with the client',
   'Training, system design, due diligence, benchmarking, process mapping']},
 {'t': 'Limited versus reasonable assurance', 'kids': [
   'Reasonable: more evidence, wider procedures, positive conclusion',
   'Limited: fewer procedures, negative conclusion',
   'The difference is depth of evidence, not the criteria']},
 {'t': 'Role boundaries', 'kids': [
   'Advice does not mean taking ownership of execution',
   'Never design a control and then assess it',
   'Management keeps the decision and the responsibility',
   'Document roles and safeguards before starting']},
 {'t': 'Assurance or advisory?', 'kids': [
   'Independent conclusion against criteria → assurance',
   'Help to improve without a conclusion → advisory',
   'Self-review created → decline or add safeguards',
   'Outside the charter → board approval first']},
]

en_s1 = [
 {'type':'p','t':'Internal audit offers two kinds of service, and the difference is the difference between “I attest” and “I help”. In assurance, the auditor compares a condition with defined criteria, gathers sufficient appropriate evidence and issues a conclusion that raises the confidence of the board and management. In advisory work, the auditor brings expertise to improve a process or system without issuing an independent assurance conclusion on that work.'},
 {'type':'p','t':'The mistake that trips candidates: assuming advisory work is second-class or prohibited. The Standards allow it explicitly, with two conditions: its nature and scope must be clearly defined, and it must not become executive responsibility. An auditor who runs a system project and then attests that the system’s controls work is reviewing their own work, which is a direct impairment of objectivity.'},
 {'type':'note','t':'Practical rule: assurance ends in a conclusion, advisory work ends in help. The moment the auditor signs an executive decision, the service has left internal auditing.'},
]

en_s2 = [
 {'type':'h','t':'1) What makes a service assurance'},
 {'type':'p','t':'Assurance is an objective evaluation of evidence against defined criteria, designed to raise the confidence of intended users. Three elements: a responsible party (management), evaluation criteria, and sufficient appropriate evidence. Remove any one and the work is not assurance.'},
 {'type':'p','t':'Two levels exist. Reasonable assurance requires wider procedures and more evidence and is phrased positively: “the controls are designed and operating effectively”. Limited assurance relies on fewer procedures and is phrased negatively: “nothing came to our attention that contradicts the criteria”. The difference is the amount of evidence and the level of confidence, not the criteria or the independence of the team.'},
 {'type':'h','t':'2) Types of assurance work'},
 {'type':'table','title':'Assurance types and what each examines',
  'head':['Type','What it examines','Example output'],
  'rows':[
   ['Risk and control assessments','Design and effectiveness of controls in a process or unit','Procurement control gap report'],
   ['Third-party and contract compliance','Supplier or partner adherence to contract and service levels','Service-level penalty estimate'],
   ['IT security and privacy audits','Access, encryption, incident response, data protection','Gap assessment against a control framework'],
   ['Performance and quality audits','Efficiency, achievement of objectives, quality of output','Performance gap against KPIs'],
   ['Operational, financial and regulatory compliance','Accuracy, policy adherence, regulatory requirements','Compliance report with observations'],
   ['Culture audits','Behaviours against stated values and conduct policies','Culture indicators and behavioural findings'],
   ['Management reporting process','Accuracy and completeness of what reaches the board','Dashboard quality assessment']]},
 {'type':'h','t':'3) Types of advisory work'},
 {'type':'table','title':'Common advisory services and their limits',
  'head':['Service','What the auditor provides','The line not to cross'],
  'rows':[
   ['Risk and control training','Workshops and content for departments','Does not later attest that what was taught works'],
   ['System design and development','Review of control requirements before build','Does not manage the project or approve the design'],
   ['Due diligence','Assessment of the target’s risk and control profile','No commercial negotiation, no investment decision'],
   ['Data privacy support','Review of privacy policies and controls','Does not become the accountable privacy officer'],
   ['Benchmarking','Comparison of practice with the market','Does not implement the fix in management’s place'],
   ['Internal control assessments','Facilitated self-assessment workshops','Does not own risk acceptance'],
   ['Process mapping','Documenting flow and risk points','Does not approve the map as a binding decision']]},
 {'type':'h','t':'4) How the scope of advisory work is set'},
 {'type':'ul','items':[
   'Purpose: the value requested and who owns the decision.',
   'Scope: systems, processes and period covered, and what is explicitly excluded.',
   'Responsibilities: who decides, who executes, where the auditor stands.',
   'Deliverables: a report, a workshop, a map, or informal advice.',
   'Resources: hours allocated and their effect on the assurance plan.',
   'Safeguards: independent review of outputs, disclosure to the board, and a time limit on the role.']},
 {'type':'h','t':'5) How advisory work turns into an independence threat'},
 {'type':'p','t':'Three recurring threats: self-review (design then assess), advocacy (adopt management’s decision and defend it to the board), and over-familiarity (becoming “management’s consultant” and losing the ability to report what management does not want to hear). Safeguards: move design back to management, have another auditor review the output, and disclose the role and its duration to the board.'},
]

en_s3 = [
 {'type':'p','t':'Exam questions hand you a management request and ask for classification and decision. The sequence: (1) is a conclusion against criteria required? assurance. (2) Is help without a conclusion required? advisory. (3) Does the work create self-review or advocacy? add safeguards or decline. (4) Does it fall outside the charter or consume the plan? board approval first.'},
 {'type':'table','title':'Quick comparison',
  'head':['Dimension','Assurance','Advisory'],
  'rows':[
   ['Output','Conclusion or opinion','Advice or supporting output'],
   ['Criteria','Defined in advance','Agreed to fit the request'],
   ['Evidence','Sufficient and appropriate','Enough for the advice'],
   ['Responsibility for execution','Management','Management'],
   ['Board disclosure','Mandatory','Mandatory when independence is affected'],
   ['Main risk','Insufficient evidence','Self-review and advocacy']]},
 {'type':'p','t':'A practical control: many functions cap advisory time (say 10–20% of hours) and document any excess. The cap is not a Standard, but it protects the function’s ability to deliver the assurance plan, and it is disclosed to the board when it matters.'},
]

en_s4 = [
 {'type':'p','t':'An industrial company’s IT director asked internal audit for three things in one meeting: (1) lead the implementation of a new ERP, (2) train department heads on payment controls, (3) attest to the board that the new system’s controls are effective once live.'},
 {'type':'table','title':'Request, classification, correct decision',
  'head':['Request','Classification','Correct decision'],
  'rows':[
   ['Leading the implementation','Executive work (first line)','Decline leadership; offer a documented control-requirements review as advice'],
   ['Training department heads','Legitimate advisory','Accept with safeguards: document the role and do not later attest to what was taught'],
   ['Attesting to control effectiveness after go-live','Assurance','Accept only if the team did not design or implement; otherwise assign another team or disclose the threat']]},
 {'type':'calc','title':'Effect of the decision on plan resources',
  'lines':[
   ['Approved annual plan hours','5,086 hours'],
   ['Full implementation request (estimate)','1,400 hours'],
   ['Share of the plan it would consume','27.5%'],
   ['Training request only','120 hours'],
   ['Share of the plan','2.4%'],
   ['Internal advisory cap (15%)','763 hours'],
   ['Decision','Accept the training, decline leadership, offer a limited control-requirements review']]},
 {'type':'p','t':'The right wording for the board: “Leading the implementation means the team will review its own work in six months, which impairs objectivity and consumes 27% of the assurance plan. We propose a control-requirements review before build (60 hours), then an independent assessment after go-live by a team that did not design it.”'},
 {'type':'note','t':'Note that declining is not refusing to cooperate. The decline is specific and comes with an alternative that serves management and protects the function, which is what “best action” questions reward.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Assurance = conclusion against criteria. Advisory = help without an independent conclusion.',
   'Reasonable: more evidence, positive conclusion. Limited: fewer procedures, negative conclusion.',
   'Seven assurance types: risk and control, third-party/contract, IT security and privacy, performance and quality, operational/financial/regulatory, culture, management reporting.',
   'Advisory types: training, system design, due diligence, privacy, benchmarking, control assessment, process mapping.',
   'Advisory scope: purpose, scope, responsibilities, deliverables, resources, safeguards.',
   'Three threats: self-review, advocacy, over-familiarity.',
   'Safeguards: move design back, independent review, disclose to the board.']},
 {'type':'note','t':'Common mistakes: treating every management request as legitimate advisory work; assuming disclosure cures a full self-review; leading a project then attesting to it; forgetting the effect of advisory hours on the assurance plan.'},
]

en_s6 = [
 {'type':'p','t':'The function provides two services: assurance that raises confidence through a conclusion against criteria, and advisory work that adds value without an independent conclusion. Assurance is reasonable or limited depending on evidence. The right decision on any request rests on three questions: is a conclusion required, will the work create self-review, and what does it cost the assurance plan?'},
 {'type':'ul','items':[
   'Assurance has three elements: responsible party, criteria, evidence.',
   'Reasonable versus limited: evidence depth and wording of the conclusion.',
   'Advisory is allowed when scoped and when executive responsibility stays with management.',
   'Self-review, advocacy and over-familiarity are the three main threats.',
   'Disclose any advisory role that affects independence to the board.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Does the auditor give a conclusion?','If yes: assurance, needing criteria and sufficient evidence'],
   ['Does management decide and execute?','If yes: advisory, with documented boundaries'],
   ['Did the team design what it will assess?','If yes: self-review; reassign the assessment or disclose'],
   ['Does the request consume the assurance plan?','Put it to the board before committing'],
   ['Is the request outside the charter?','Do not accept until the charter is amended and approved']]},
]

en['mcq'] = [
 {'q':'What distinguishes assurance from advisory work?',
  'opts':['Assurance is only provided to the board',
          'Assurance issues an objective conclusion against defined criteria',
          'Assurance needs no evidence if the auditor is experienced',
          'Assurance requires management’s agreement with the conclusion'],
  'a':1,
  'why':'Assurance is an objective conclusion based on sufficient appropriate evidence against criteria. Option D conflicts with independence and option C with the evidence requirement.'},
 {'q':'The essential difference between reasonable and limited assurance is:',
  'opts':['Reasonable is signed by the CAE and limited by an auditor',
          'Reasonable relies on more evidence and wider procedures and is phrased positively',
          'Limited is used only for IT security reviews',
          'Limited needs no evaluation criteria'],
  'a':1,
  'why':'Both use the same criteria and the same team; the difference is evidence depth, confidence level and whether the conclusion is positive or negative.'},
 {'q':'An operations manager asks internal audit to manage a new inventory system implementation. What is the most appropriate action?',
  'opts':['Accept, because it adds value',
          'Refuse any involvement with the project',
          'Accept a control-requirements review as advice and decline managing the project',
          'Accept, provided it is disclosed to the board'],
  'a':2,
  'why':'Managing the project is executive work that creates self-review when the system is later assessed. Disclosure does not remove the threat; the solution is advice on control requirements without execution.'},
 {'q':'Which is NOT a type of assurance service performed by internal audit?',
  'opts':['IT security and privacy audits',
          'Audits of organizational culture',
          'Designing and operating payment controls',
          'Audits of the management reporting process'],
  'a':2,
  'why':'Designing and operating controls is management work (first line). Internal audit assesses design and effectiveness; it does not operate controls.'},
 {'q':'In an advisory engagement, what remains management’s responsibility rather than the auditor’s?',
  'opts':['Defining the scope of the service',
          'The executive decision and responsibility for the outcome',
          'Documenting the deliverables',
          'Disclosing the role to the board'],
  'a':1,
  'why':'Advisory transfers expertise, not accountability. The decision, execution and outcome belong to management, while the auditor documents scope and outputs and discloses the role.'},
 {'q':'A function spends 40% of its hours on advisory services. What is the greatest risk?',
  'opts':['The function becomes too expensive',
          'Erosion of assurance coverage and loss of independent perspective',
          'The function produces more reports',
          'The team becomes harder to train'],
  'a':1,
  'why':'Heavy advisory time cuts assurance coverage and creates over-familiarity and advocacy, weakening the function’s ability to give the board an independent view.'},
 {'q':'An auditor is asked to attest to the effectiveness of controls they designed. How should this be classified?',
  'opts':['Acceptable assurance because they know the design best',
          'A legitimate advisory service',
          'A self-review threat that must be addressed by another reviewer or disclosure',
          'Limited assurance needing no safeguards'],
  'a':2,
  'why':'Assessing your own design is a self-review threat. The treatment is to assign the assessment elsewhere or make full disclosure of the threat and safeguards to the board.'},
 {'q':'Which statement correctly describes how advisory scope is set?',
  'opts':['Left open to meet management needs',
          'Defined by purpose, scope, responsibilities, deliverables, resources and safeguards',
          'Defined after the deliverables are issued',
          'Set by management alone without internal audit'],
  'a':1,
  'why':'Defining scope up front is what prevents scope creep and drift into executive responsibility. The agreement covers purpose, scope, responsibilities, deliverables, resources and safeguards.'},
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

d = {'slug':'c1-02','crumb_ar':'الجزء الأول · القسم أ · الموضوع ٢','crumb_en':'Part 1 · Section A · Topic 2',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-02.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
