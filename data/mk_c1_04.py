# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'النزاهة والموضوعية وحماية الموضوعية'
ar['sub'] = ('الجزء الأول · القسم ب (الأخلاقيات والمهنية) — النزاهة والشجاعة المهنية، السلوك القانوني والأخلاقي، '
             'تحليل معضلات القرار، مصادر ضعف الموضوعية (المراجعة الذاتية والمعارف الشخصية وتضارب المصالح)، '
             'والسياسات التي تحميها: إعادة الإسناد، الإشراف الخارجي، الإفصاح، وسياسة الهدايا.')

ar['tree'] = [
 {'t': 'النزاهة (المعيار 1)', 'kids': [
   '1.1 الصدق والشجاعة المهنية',
   '1.2 توقعات المنشأة الأخلاقية',
   '1.3 السلوك القانوني والأخلاقي']},
 {'t': 'الموضوعية (المعيار 2)', 'kids': [
   '2.1 الموضوعية الفردية: لا خضوع للحكم',
   '2.2 حماية الموضوعية',
   '2.3 الإفصاح عن ضعف الموضوعية']},
 {'t': 'مصادر ضعف الموضوعية', 'kids': [
   'تحيّز المراجعة الذاتية',
   'تحيّز المعارف الشخصية',
   'تضارب المصالح المالي أو الوظيفي',
   'الضغط الإداري والمجاملة']},
 {'t': 'سياسات حماية الموضوعية', 'kids': [
   'إعادة إسناد المهمة',
   'الإشراف أو التنفيذ الخارجي',
   'الإفصاح قبل البدء',
   'سياسة الهدايا والمجاملات',
   'مراجعة مستقلة للمخرجات']},
 {'t': 'معضلة القرار الأخلاقي', 'kids': [
   'تحديد الوقائع والأطراف',
   'تحديد المعيار أو المبدأ المنطبق',
   'توليد البدائل ونتائجها',
   'القرار والتوثيق والإبلاغ']},
]

s1 = [
 {'type':'p','t':'الأخلاقيات في امتحان CIA ليست فصلًا نظريًا عن الفضيلة، بل اختبارًا لسلوك محدد في موقف محدد: ماذا تفعل حين يطلب منك مديرك التنفيذي تأجيل ملاحظة؟ ماذا تقول حين تكتشف أن موردًا كبيرًا يملكه شقيق المدير المالي؟ وماذا تفعل بهدية وصلت قبل أسبوع من مراجعة عقد؟'},
 {'type':'p','t':'النزاهة هي الأساس: الصدق في التقرير، والشجاعة في قول ما لا يريد المسؤول سماعه، والالتزام بالقانون والسياسات. الموضوعية هي الأداة: أن يصدر الحكم المهني بلا تحيّز لصالح أحد. الوظيفة التي تفقد النزاهة تفقد سبب وجودها؛ والوظيفة التي تفقد الموضوعية تصبح صوت الإدارة لا صوت التأكيد.'},
 {'type':'note','t':'قاعدة عملية: كل سؤال أخلاقي في الامتحان يمر بثلاثة أسئلة — ما الوقائع؟ ما المعيار؟ وما البديل الذي يحفظ الدور؟ الإجابة الصحيحة لا تكون «الإفصاح فقط» إلا إذا كان التهديد غير قابل للإزالة.'},
]

s2 = [
 {'type':'h','t':'١) النزاهة: العناصر الثلاثة (المعيار 1)'},
 {'type':'p','t':'المعيار 1.1 يطلب الصدق والشجاعة المهنية: أن يقول المراجع ما يعرفه، وأن يرفع النتائج غير المريحة، وأن يقاوم ضغط تعديل الاستنتاج. المعيار 1.2 يطلب فهم توقعات المنشأة الأخلاقية (مدونة السلوك، السياسات، القيم)، والمعيار 1.3 يطلب الالتزام القانوني والأخلاقي: أن يعرف المراجع القوانين واللوائح المنطبقة على نشاطه وعلى المنشأة، وألا يشارك في نشاط مخالف.'},
 {'type':'p','t':'الشجاعة المهنية هي الجزء الذي يُختبر عمليًا: الفرق بين مراجع «مهذب» يوافق على صياغة مخففة، ومراجع «مهني» يوضح الأثر ويترك القرار لمن يملكه. الشجاعة لا تعني العداء؛ تعني أن التقرير يقول الحقيقة بلغة دقيقة.'},
 {'type':'h','t':'٢) تحليل المعضلة الأخلاقية بخطوات'},
 {'type':'ol','items':[
   'اجمع الوقائع: من طلب ماذا، ومتى، وما الدليل.',
   'حدد الأطراف ومصالحهم: الإدارة، المجلس، الأطراف الخارجية، المراجع نفسه.',
   'حدد المعيار المنطبق: ميثاق، سياسة، قانون، مبدأ من مبادئ المعايير.',
   'ولّد بديلين أو ثلاثة، وقيّم نتيجة كل بديل على المنشأة وعلى الوظيفة.',
   'اختر البديل الذي يحفظ النزاهة والموضوعية ويقلل الضرر.',
   'وثّق القرار، وأبلغ المستوى المناسب (المجلس عند الحاجة).']},
 {'type':'h','t':'٣) مصادر ضعف الموضوعية (المعايير 2.1 و2.2)'},
 {'type':'table','title':'المصدر، أمثلة، والمعالجة',
  'head':['المصدر','أمثلة','المعالجة'],
  'rows':[
   ['تحيّز المراجعة الذاتية','مراجع صمّم أو نفّذ ضابطًا ثم يقيمه','نقل التقييم لمراجع آخر أو فريق خارجي'],
   ['تحيّز المعارف الشخصية','صداقة أو عداء سابق مع مدير تحت المراجعة','تغيير المراجع أو تدوير المهمة'],
   ['تضارب مصالح مالي','أسهم في شركة تحت المراجعة، أو قرض شخصي','الاستبعاد الكامل والإفصاح'],
   ['تضارب مصالح وظيفي','عرض عمل من إدارة تحت المراجعة','الاستبعاد والإفصاح للمجلس'],
   ['الضغط الإداري','طلب تأجيل ملاحظة أو تخفيفها','الرفض والتصعيد'],
   ['المجاملة','هدية أو ضيافة من جهة تحت المراجعة','رفض أو إفصاح قبل القبول']]},
 {'type':'h','t':'٤) سياسات تحمي الموضوعية'},
 {'type':'ul','items':[
   'سياسة هدايا مكتوبة: حد قيمي واضح، وإفصاح إلزامي، وسجل للهدايا المقبولة.',
   'إعادة إسناد المهام عند وجود ضعف، مع توثيق السبب.',
   'إشراف خارجي على المهمة أو تنفيذها خارجيًا عند ضعف داخلي.',
   'الإفصاح المسبق للمجلس عن أي ضعف جوهري والضمانة المطبقة (2.3).',
   'مراجعة مستقلة لمخرجات الخدمات الاستشارية.',
   'إقرار سنوي من كل مراجع بعدم وجود تضارب مصالح.']},
 {'type':'p','t':'نقطة دقيقة: سياسة الهدايا لا تهدف إلى منع المجاملة الإنسانية، بل إلى منع توقع تأثير. لذلك تُقاس بقيمتها وتوقيتها وعلاقتها بالعمل: هدية من مورد قبل ترسية عقد خطر، وهدية من نفس المورد بعد انتهاء العلاقة بسنوات ليست كذلك.'},
]

s3 = [
 {'type':'p','t':'في الأسئلة الأخلاقية، الإجابة الصحيحة غالبًا ليست «أبلغ فورًا» ولا «تجاهل»، بل خطوة محددة: توقّف، وثّق، راجع المعيار، ثم إفصح أو أعد الإسناد. أما التصعيد الفوري للمجلس فيكون عندما تكون الإدارة نفسها طرفًا في الضغط أو التضارب.'},
 {'type':'table','title':'الموقف والخطوة الأولى الصحيحة',
  'head':['الموقف','الخطوة الأولى'],
  'rows':[
   ['مراجع يقيم عملًا صمّمه','إعادة الإسناد قبل بدء العمل'],
   ['هدية من مورد تحت المراجعة','رفض الهدية أو إفصاح قبل القبول'],
   ['طلب تأجيل ملاحظة جوهرية','رفض التأجيل وتوثيق الطلب'],
   ['زوج المراجع يعمل في الإدارة المالية','إفصاح واستبعاد من مهام الخزينة والحسابات'],
   ['عرض عمل من إدارة ستُراجع','إفصاح واستبعاد من تلك المهام'],
   ['شك في مخالفة قانونية','استشارة قانونية وتوثيق وإبلاغ المستوى المناسب']]},
 {'type':'p','t':'الخطأ الشائع في الاختبار: اختيار «الإفصاح» كحل كامل لمراجعة ذاتية. الإفصاح يوثّق ولا يحيّد؛ المعيار يطلب حماية الموضوعية أولًا، والإفصاح مكمّل.'},
]

s4 = [
 {'type':'p','t':'شركة تجارية: مشتريات بمبلغ ١٢ مليون ريال سنويًا من مورد يملكه شقيق المدير المالي. المدير المالي طلب من المراجعة الداخلية «عدم إثارة الموضوع في التقرير لأنه سُجّل في الإفصاح السنوي». وفي نفس الشهر، أرسل المورد ساعة بقيمة ٣٬٨٠٠ ريال إلى المدير التنفيذي للمراجعة، وأحد المراجعين زوجته تعمل محاسبة في قسم الحسابات الدائنة الذي سيُراجع.'},
 {'type':'table','title':'الوقائع والتحليل والقرار',
  'head':['الواقعة','التحليل','القرار'],
  'rows':[
   ['مورد يملكه شقيق المدير المالي','معاملة طرف ذي علاقة؛ الإفصاح في القوائم لا يمنع تقييم الضوابط','إدراجها في نطاق المراجعة كخطر عالٍ'],
   ['طلب عدم إثارة الموضوع','ضغط لتغيير النتائج، تهديد للنزاهة','رفض وتوثيق وإبلاغ لجنة المراجعة'],
   ['ساعة بقيمة ٣٬٨٠٠ ريال','هدية من جهة مرتبطة بمورد تحت المراجعة','رفض الهدية وإفصاح'],
   ['زوجة المراجع في الحسابات الدائنة','تضارب مصالح / معارف شخصية','استبعاد المراجع من المهمة وإعادة الإسناد']]},
 {'type':'calc','title':'أهمية المبلغ في تحديد مستوى المراجعة',
  'lines':[
   ['إجمالي المشتريات السنوية','١٢٬٠٠٠٬٠٠٠ ريال'],
   ['حد الأهمية التشغيلية المحدد للشركة (٠٫٥٪ من الإيرادات ٦٤٠ مليون)','٣٬٢٠٠٬٠٠٠ ريال'],
   ['مشتريات المورد موضع الشك','١٬٩٠٠٬٠٠٠ ريال'],
   ['نسبة المورد من إجمالي المشتريات','١٥٫٨٪'],
   ['حجم العينة المقترح لاختبار الأسعار (٦٠ معاملة × ٣٢٬٠٠٠ متوسط)','١٬٩٢٠٬٠٠٠ ريال'],
   ['القرار','مورد جوهري: يُختبر كاملًا لا بالعينة']]},
 {'type':'p','t':'الصياغة الصحيحة للتقرير: «المورد مملوك لطرف ذي علاقة، ويستحوذ على ١٥٫٨٪ من المشتريات. الإفصاح في القوائم يعالج العرض، لكنه لا يعالج خطر تجاوز المنافسة وتضخم الأسعار. اختبرنا ٦٠ معاملة ووجدنا فارق سعر ٧٪ مقابل عروض مماثلة، أي ١٣٣ ألف ريال سنويًا».'},
 {'type':'note','t':'لاحظ أن الرقم يحوّل ملاحظة أخلاقية إلى نتيجة قابلة للتصرف: بدون الرقم تصبح الملاحظة رأيًا، ومع الرقم تصبح قرارًا.'},
]

s5 = [
 {'type':'ul','items':[
   'النزاهة: 1.1 صدق وشجاعة، 1.2 توقعات المنشأة، 1.3 سلوك قانوني.',
   'الموضوعية: 2.1 فردية، 2.2 حماية، 2.3 إفصاح.',
   'مصادر الضعف: مراجعة ذاتية، معارف شخصية، تضارب مصالح، ضغط، مجاملة.',
   'سياسات الحماية: إعادة إسناد، إشراف خارجي، إفصاح مسبق، سياسة هدايا، إقرار سنوي.',
   'الإفصاح يوثّق ولا يحيّد؛ الحماية تأتي أولًا.',
   'طلب تغيير النتيجة = تهديد للنزاهة، والرد رفض وتوثيق وتصعيد.']},
 {'type':'note','t':'أخطاء شائعة: اعتبار الإفصاح في القوائم كافيًا لمعالجة تضارب مصالح في المشتريات؛ قبول هدية «لأن قيمتها صغيرة» دون النظر لعلاقتها بالعمل؛ سؤال المراجع عن رأيه في صياغة مخففة بدل رفع الملاحظة؛ ونسيان توثيق القرار الأخلاقي.'},
]

s6 = [
 {'type':'p','t':'النزاهة هي التزام الصدق والشجاعة والسلوك القانوني، والموضوعية هي ضمان أن الحكم المهني غير خاضع. تُحل المعضلات بخطوات: وقائع، معيار، بدائل، قرار، توثيق، إبلاغ. وتُحمى الموضوعية بسياسات عملية لا بنوايا حسنة.'},
 {'type':'ul','items':[
   'الشجاعة المهنية تعني قول النتيجة غير المريحة بلغة دقيقة.',
   'تحيّز المراجعة الذاتية أخطر مصادر الضعف لأنه يبدو منطقيًا.',
   'تضارب المصالح يُعالج بالاستبعاد لا بالإفصاح وحده.',
   'سياسة الهدايا تُقاس بالقيمة والتوقيت والعلاقة.',
   'كل قرار أخلاقي يُوثّق ويُبلَّغ للمستوى المناسب.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل المراجع طرف في العمل؟','إعادة إسناد قبل البدء'],
   ['هل يوجد تضارب مالي أو وظيفي؟','استبعاد وإفصاح'],
   ['هل الطلب يغيّر نتيجة؟','رفض وتوثيق وتصعيد للمجلس'],
   ['هل الهدية من جهة تحت المراجعة؟','رفض أو إفصاح قبل القبول'],
   ['هل المعضلة غير واضحة المعيار؟','استشارة قانونية أو مهنية وتوثيق'],
   ['هل الضعف جوهري ولا يمكن إزالته؟','إفصاح كامل للمجلس (2.3)']]},
]

ar['mcq'] = [
 {'q':'أي مما يلي يمثل الشجاعة المهنية في المعيار 1.1؟',
  'opts':['تخفيف صياغة الملاحظة حتى لا تُغضب الإدارة',
          'رفع نتيجة غير مريحة بدليل كافٍ رغم ضغط الإدارة',
          'تأجيل التقرير حتى تهدأ الأمور',
          'إبلاغ الملاحظة شفهيًا فقط'],
  'a':1,
  'why':'الشجاعة المهنية هي قول ما يعرفه المراجع بوضوح ودليل. التخفيف والتأجيل والإبلاغ الشفهي كلها صور لتجنّب النتيجة لا لقولها.'},
 {'q':'مدير مالي يطلب عدم إثارة موضوع مشتريات من مورد يملكه شقيقه في التقرير، بحجة وجود إفصاح في القوائم. ما التقييم الصحيح؟',
  'opts':['الإفصاح في القوائم يعالج الموضوع بالكامل',
          'الإفصاح يعالج العرض ولا يعالج خطر تجاوز المنافسة وتضخم الأسعار',
          'الموضوع خارج نطاق المراجعة الداخلية',
          'يُترك القرار للمدير المالي لأنه صاحب النشاط'],
  'a':1,
  'why':'الإفصاح المحاسبي يعالج العرض، لكن مخاطر المعاملات مع الأطراف ذات العلاقة (تجاوز المنافسة، الأسعار، الموافقات) تبقى محل مراجعة، وطلب عدم الإثارة ضغط على النزاهة.'},
 {'q':'أي إجراء يعالج تحيّز المراجعة الذاتية معالجة فعلية؟',
  'opts':['الإفصاح في التقرير',
          'نقل التقييم إلى مراجع آخر لم يشارك في التصميم أو التنفيذ',
          'زيادة حجم العينة',
          'تأجيل التقييم سنة'],
  'a':1,
  'why':'التحيّز ناتج عن مشاركة المراجع في العمل، فلا يزيله تغيير في الإجراءات أو الإفصاح؛ يزيله استبعاد المراجع من التقييم.'},
 {'q':'هدية بقيمة ٣٬٨٠٠ ريال من مورد سُراجع عقده بعد أسبوع. ما التصرف الأنسب؟',
  'opts':['قبولها لأنها ضمن حدود العرف',
          'قبولها وتسجيلها في سجل الهدايا فقط',
          'رفضها أو الإفصاح عنها قبل القبول',
          'تأجيل قبولها إلى ما بعد المراجعة'],
  'a':2,
  'why':'قرب موعد المراجعة يجعل التوقع بالتأثير ظاهرًا. القاعدة: رفض أو إفصاح قبل القبول، ولا يُقبل التوقيت الملتوي لتجنّب الإفصاح.'},
 {'q':'مراجع زوجته محاسبة في قسم الحسابات الدائنة المطلوب مراجعته. ما الإجراء الأول؟',
  'opts':['أن يراجع القسم لأنه لا يشارك زوجته في العمل',
          'إفصاح واستبعاد من المهمة',
          'مراجعة القسم بمساعدة مراجع آخر دون إبلاغ',
          'تأجيل المهمة إلى السنة القادمة'],
  'a':1,
  'why':'وجود قريب مباشر في النشاط المراجَع تضارب مصالح ظاهر. الإجراء الأول هو الإفصاح والاستبعاد، لا المشاركة الجزئية.'},
 {'q':'ما العنصر الذي يطلبه المعيار 1.2 من المراجع الداخلي؟',
  'opts':['وضع سياسة أخلاقية للمنشأة',
          'فهم توقعات المنشأة الأخلاقية والالتزام بها',
          'معاقبة الموظفين المخالفين',
          'إعداد مدونة سلوك للفرع'],
  'a':1,
  'why':'1.2 يطلب فهم توقعات المنشأة الأخلاقية (السياسات والقيم ومدونة السلوك). وضع السياسات وفرض العقوبات مسؤولية الإدارة، لا المراجعة الداخلية.'},
 {'q':'في معضلة أخلاقية معقدة، ما الترتيب الصحيح للخطوات؟',
  'opts':['القرار ثم جمع الوقائع ثم التوثيق',
          'جمع الوقائع وتحديد المعيار وتوليد البدائل ثم القرار والتوثيق',
          'إبلاغ المجلس قبل معرفة الوقائع',
          'استشارة الإدارة التنفيذية ثم تنفيذ طلبها'],
  'a':1,
  'why':'التحليل الأخلاقي يبدأ بالوقائع والمعيار، ثم البدائل ونتائجها، ثم القرار والتوثيق. القفز إلى القرار أو إلى التصعيد قبل الوقائع يضعف الموقف.'},
 {'q':'متى يكون الإفصاح للمجلس هو الإجراء الكافي؟',
  'opts':['عندما يكون التهديد مراجعة ذاتية كاملة',
          'عندما يكون التهديد غير قابل للإزالة أو عندما تكون الإدارة نفسها طرفًا في التضارب',
          'عندما يكون المراجع مشغولًا',
          'عندما تكون الملاحظة بسيطة'],
  'a':1,
  'why':'الإفصاح وحده يُستخدم عندما يتعذر إزالة التهديد أو عندما يكون المستوى الإداري نفسه طرفًا، وحينها يكون المجلس الجهة التي تحمي الوظيفة وتقرر.'},
]

en = {}
en['title'] = 'Integrity, objectivity and safeguarding objectivity'
en['sub'] = ('Part 1 · Section B (Ethics and Professionalism) — integrity and professional courage, legal and ethical '
             'behaviour, analysing ethical dilemmas, the sources of impaired objectivity (self-review, familiarity, '
             'conflicts of interest) and the policies that protect it: reassignment, external supervision, disclosure '
             'and gifts.')

en['tree'] = [
 {'t': 'Integrity (Principle 1)', 'kids': [
   '1.1 Honesty and professional courage',
   '1.2 The organization’s ethical expectations',
   '1.3 Legal and ethical behaviour']},
 {'t': 'Objectivity (Principle 2)', 'kids': [
   '2.1 Individual objectivity: no subordination of judgement',
   '2.2 Safeguarding objectivity',
   '2.3 Disclosing impairments']},
 {'t': 'Sources of impaired objectivity', 'kids': [
   'Self-review bias',
   'Familiarity bias',
   'Financial or employment conflicts of interest',
   'Management pressure and favours']},
 {'t': 'Policies that protect objectivity', 'kids': [
   'Reassigning the engagement',
   'External supervision or delivery',
   'Disclosure before starting',
   'A gifts and hospitality policy',
   'Independent review of outputs']},
 {'t': 'The ethical decision', 'kids': [
   'Establish the facts and parties',
   'Identify the applicable standard',
   'Generate alternatives and consequences',
   'Decide, document and report']},
]

en_s1 = [
 {'type':'p','t':'Ethics in the CIA exam is not a chapter about virtue; it is a test of specific behaviour in a specific situation. What do you do when the CFO asks you to postpone a finding? What do you say when you discover that a major supplier is owned by the CFO’s brother? And what happens when a gift arrives a week before a contract audit?'},
 {'type':'p','t':'Integrity is the foundation: honesty in reporting, courage to say what the person in charge does not want to hear, and compliance with law and policy. Objectivity is the instrument: judgement free of bias toward anyone. A function that loses integrity loses its reason to exist; a function that loses objectivity becomes management’s voice rather than an assurance voice.'},
 {'type':'note','t':'Practical rule: every ethics question passes through three questions — what are the facts, what is the standard, and what alternative preserves the role? The right answer is rarely “disclose” alone unless the threat cannot be removed.'},
]

en_s2 = [
 {'type':'h','t':'1) Integrity: the three elements (Principle 1)'},
 {'type':'p','t':'Standard 1.1 requires honesty and professional courage: saying what you know, raising uncomfortable results, and resisting pressure to change a conclusion. Standard 1.2 requires understanding the organization’s ethical expectations (code of conduct, policies, values), and Standard 1.3 requires legal and ethical behaviour: knowing the laws and regulations that apply to the work and to the organization, and not taking part in unlawful activity.'},
 {'type':'p','t':'Professional courage is the part tested in practice: the difference between a polite auditor who accepts softened wording and a professional one who states the impact and leaves the decision to whoever owns it. Courage is not hostility; it is a report that states the truth precisely.'},
 {'type':'h','t':'2) Working through an ethical dilemma'},
 {'type':'ol','items':[
   'Establish the facts: who asked for what, when, and what evidence exists.',
   'Identify the parties and their interests: management, the board, external parties, the auditor.',
   'Identify the applicable standard: charter, policy, law, or a principle of the Standards.',
   'Generate two or three alternatives and assess each outcome for the organization and the function.',
   'Choose the alternative that preserves integrity and objectivity with the least harm.',
   'Document the decision and report to the appropriate level, the board where needed.']},
 {'type':'h','t':'3) Sources of impaired objectivity (Standards 2.1 and 2.2)'},
 {'type':'table','title':'Source, examples, treatment',
  'head':['Source','Examples','Treatment'],
  'rows':[
   ['Self-review bias','An auditor designed or implemented a control and now assesses it','Move the assessment to another auditor or an external team'],
   ['Familiarity bias','Friendship or a past conflict with a manager under review','Change the auditor or rotate the engagement'],
   ['Financial conflict','Shares in a company under review, or a personal loan','Full exclusion and disclosure'],
   ['Employment conflict','A job offer from the unit under review','Exclusion and disclosure to the board'],
   ['Management pressure','A request to delay or soften a finding','Refuse and escalate'],
   ['Favours','A gift or hospitality from a party under review','Decline, or disclose before accepting']]},
 {'type':'h','t':'4) Policies that protect objectivity'},
 {'type':'ul','items':[
   'A written gifts policy: a clear value threshold, mandatory disclosure and a log of accepted gifts.',
   'Reassignment of engagements where an impairment exists, with the reason documented.',
   'External supervision or delivery where the internal safeguard is weak.',
   'Prior disclosure to the board of any significant impairment and the safeguard applied (2.3).',
   'Independent review of advisory outputs.',
   'An annual declaration by every auditor of any conflict of interest.']},
 {'type':'p','t':'A precise point: a gifts policy is not meant to forbid human courtesy but to prevent an expectation of influence. That is why value, timing and relationship to the work all matter: a gift from a supplier before a contract award is a threat; the same gift years after the relationship ended is not.'},
]

en_s3 = [
 {'type':'p','t':'In ethics questions the right answer is rarely “report immediately” or “ignore it”; it is a specific step: stop, document, check the standard, then disclose or reassign. Immediate escalation to the board applies when management itself is party to the pressure or the conflict.'},
 {'type':'table','title':'Situation and the first correct step',
  'head':['Situation','First step'],
  'rows':[
   ['An auditor assessing work they designed','Reassign before the work starts'],
   ['A gift from a supplier under review','Decline, or disclose before accepting'],
   ['A request to delay a significant finding','Refuse the delay and document the request'],
   ['An auditor’s spouse works in finance','Disclose and exclude from treasury and accounting work'],
   ['A job offer from a unit to be audited','Disclose and exclude from those engagements'],
   ['Suspicion of a legal breach','Obtain legal advice, document, report to the right level']]},
 {'type':'p','t':'The common exam error is choosing “disclosure” as a complete cure for self-review. Disclosure records; it does not neutralise. The Standards require objectivity to be safeguarded first, with disclosure as an addition.'},
]

en_s4 = [
 {'type':'p','t':'A trading company buys SAR 12 million a year from a supplier owned by the CFO’s brother. The CFO asked internal audit “not to raise it in the report because it is already in the annual disclosures”. The same month, the supplier sent the CAE a SAR 3,800 watch, and one auditor’s wife works as an accountant in the accounts payable unit about to be audited.'},
 {'type':'table','title':'Facts, analysis, decision',
  'head':['Fact','Analysis','Decision'],
  'rows':[
   ['Supplier owned by the CFO’s brother','A related-party transaction; disclosure does not replace control testing','Include it in scope as a high risk'],
   ['Request not to raise it','Pressure to change results; an integrity threat','Refuse, document and report to the audit committee'],
   ['A SAR 3,800 watch','A gift from a party connected to a supplier under review','Decline the gift and disclose'],
   ['Auditor’s wife in accounts payable','A conflict and familiarity issue','Exclude the auditor and reassign the work']]},
 {'type':'calc','title':'Materiality of the amount for scoping',
  'lines':[
   ['Annual purchases','SAR 12,000,000'],
   ['Company performance materiality (0.5% of SAR 640m revenue)','SAR 3,200,000'],
   ['Purchases from the supplier in question','SAR 1,900,000'],
   ['Supplier share of total purchases','15.8%'],
   ['Proposed sample for price testing (60 transactions × SAR 32,000 average)','SAR 1,920,000'],
   ['Decision','A material supplier: test it fully, not by sample']]},
 {'type':'p','t':'The right wording for the report: “The supplier is owned by a related party and accounts for 15.8% of purchases. Disclosure addresses presentation, not the risk of bypassed competition and inflated prices. We tested 60 transactions and found a 7% price variance against comparable quotes, about SAR 133,000 a year.”'},
 {'type':'note','t':'Notice how the number turns an ethical observation into an actionable result: without it the point is an opinion, with it the point is a decision.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Integrity: 1.1 honesty and courage, 1.2 the organization’s expectations, 1.3 legal behaviour.',
   'Objectivity: 2.1 individual, 2.2 safeguarding, 2.3 disclosure.',
   'Sources: self-review, familiarity, conflicts of interest, pressure, favours.',
   'Protective policies: reassignment, external supervision, prior disclosure, a gifts policy, an annual declaration.',
   'Disclosure records; it does not neutralise. Safeguard first.',
   'A request to change a result is an integrity threat; the response is refusal, documentation and escalation.']},
 {'type':'note','t':'Common mistakes: treating financial statement disclosure as enough for a procurement conflict; accepting a gift “because it is small” without regard to timing; asking an auditor for softened wording instead of raising the finding; forgetting to document the ethical decision.'},
]

en_s6 = [
 {'type':'p','t':'Integrity is the commitment to honesty, courage and lawful behaviour; objectivity is the guarantee that judgement is not subordinated. Dilemmas are resolved in steps: facts, standard, alternatives, decision, documentation, reporting. Objectivity is protected by practical policies, not good intentions.'},
 {'type':'ul','items':[
   'Professional courage means stating an uncomfortable result precisely.',
   'Self-review bias is the most dangerous source because it feels logical.',
   'Conflicts of interest are treated by exclusion, not disclosure alone.',
   'Gifts are judged by value, timing and relationship to the work.',
   'Every ethical decision is documented and reported to the right level.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Is the auditor party to the work?','Reassign before starting'],
   ['Is there a financial or employment conflict?','Exclude and disclose'],
   ['Does the request change a result?','Refuse, document and escalate to the board'],
   ['Is the gift from a party under review?','Decline, or disclose before accepting'],
   ['Is the standard unclear?','Seek legal or professional advice and document'],
   ['Is the impairment significant and unavoidable?','Full disclosure to the board (2.3)']]},
]

en['mcq'] = [
 {'q':'Which behaviour demonstrates professional courage under Standard 1.1?',
  'opts':['Softening a finding so management is not upset',
          'Raising an uncomfortable result with sufficient evidence despite pressure',
          'Delaying the report until things settle',
          'Reporting the finding orally only'],
  'a':1,
  'why':'Professional courage means stating what the auditor knows, clearly and with evidence. Softening, delaying and oral-only reporting all avoid the result rather than state it.'},
 {'q':'The CFO asks internal audit not to raise purchases from a supplier owned by his brother, arguing it is already disclosed. What is the correct assessment?',
  'opts':['Disclosure in the statements resolves the matter',
          'Disclosure addresses presentation, not the risk of bypassed competition and inflated prices',
          'The matter is outside internal audit scope',
          'The decision belongs to the CFO because he owns the process'],
  'a':1,
  'why':'Accounting disclosure addresses presentation, while related-party risks (competition, pricing, approvals) remain auditable. The request not to raise it is pressure on integrity.'},
 {'q':'Which action actually addresses self-review bias?',
  'opts':['Disclosing it in the report',
          'Moving the assessment to an auditor who did not design or implement the control',
          'Increasing the sample size',
          'Postponing the assessment for a year'],
  'a':1,
  'why':'The bias comes from participation, so procedural changes or disclosure do not remove it; removing the auditor from the assessment does.'},
 {'q':'A SAR 3,800 gift arrives from a supplier whose contract is audited next week. What is the most appropriate response?',
  'opts':['Accept it because it is within customary limits',
          'Accept it and log it in the gifts register',
          'Decline it, or disclose before accepting',
          'Delay accepting it until after the audit'],
  'a':2,
  'why':'The proximity to the audit makes the expectation of influence evident. The rule is to decline or disclose before accepting; shifting the timing to avoid disclosure does not help.'},
 {'q':'An auditor’s spouse works as an accountant in the accounts payable unit to be audited. What is the first action?',
  'opts':['Audit the unit because they do not work together',
          'Disclose and exclude the auditor from the engagement',
          'Audit with a colleague’s help without telling anyone',
          'Postpone the engagement to next year'],
  'a':1,
  'why':'A close family member in the activity under review is an evident conflict. The first action is disclosure and exclusion, not partial participation.'},
 {'q':'What does Standard 1.2 require of the internal auditor?',
  'opts':['Writing the organization’s ethics policy',
          'Understanding and adhering to the organization’s ethical expectations',
          'Disciplining employees who breach the code',
          'Preparing a code of conduct for a branch'],
  'a':1,
  'why':'1.2 requires understanding the organization’s ethical expectations. Writing policies and imposing discipline are management responsibilities.'},
 {'q':'In a complex ethical dilemma, what is the correct order?',
  'opts':['Decide, then gather facts, then document',
          'Gather facts, identify the standard, generate alternatives, then decide and document',
          'Report to the board before establishing the facts',
          'Consult executive management and follow its instruction'],
  'a':1,
  'why':'Ethical analysis starts with facts and the applicable standard, then alternatives and consequences, then the decision and documentation. Jumping to a decision or to escalation weakens the position.'},
 {'q':'When is disclosure to the board the sufficient action?',
  'opts':['When the threat is a complete self-review',
          'When the threat cannot be removed, or when management itself is party to the conflict',
          'When the auditor is busy',
          'When the finding is minor'],
  'a':1,
  'why':'Disclosure alone is used when the threat cannot be removed or when the management level itself is party to it; the board is then the body that protects the function and decides.'},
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

d = {'slug':'c1-04','crumb_ar':'الجزء الأول · القسم ب · الموضوع ٤','crumb_en':'Part 1 · Section B · Topic 4',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-04.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
