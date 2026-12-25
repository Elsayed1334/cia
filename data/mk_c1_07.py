# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'إدارة المخاطر: الأنواع والدورة والاستجابات'
ar['sub'] = ('الجزء الأول · القسم ج — أنواع المخاطر (استراتيجية وتشغيلية ومالية وامتثال وسمعة وبيئية)، '
             'المخاطر الكامنة مقابل المتبقية، شهية المخاطر والحدود المقبولة، دورة إدارة المخاطر، '
             'الاستجابات الأربع (تجنّب، تخفيف، مشاركة، قبول)، وتقييم المراجع الداخلي لفعالية العملية.')

ar['tree'] = [
 {'t': 'أنواع المخاطر', 'kids': [
   'استراتيجية: فشل في تحقيق الأهداف',
   'تشغيلية: أخطاء العمليات والأفراد والأنظمة',
   'مالية: سيولة وائتمان وسعر صرف وفائدة',
   'امتثال: مخالفة القوانين واللوائح',
   'سمعة: أثر الثقة العامة',
   'بيئية واجتماعية واستدامة']},
 {'t': 'الكامنة مقابل المتبقية', 'kids': [
   'الكامنة قبل الضوابط',
   'المتبقية بعد الضوابط',
   'فعالية الضابط = الفرق بينهما']},
 {'t': 'شهية المخاطر والحدود', 'kids': [
   'الشهية: مقدار المخاطرة المقبول لتحقيق الأهداف',
   'الحدود: سقف قابل للقياس لكل نوع',
   'العلاقة بين الشهية والاستراتيجية']},
 {'t': 'دورة إدارة المخاطر', 'kids': [
   'تحديد المخاطر',
   'تقييم الاحتمال والأثر',
   'ترتيب الأولويات',
   'الاستجابة',
   'المتابعة والإبلاغ']},
 {'t': 'الاستجابات الأربع', 'kids': [
   'التجنّب',
   'التخفيف بالضوابط',
   'المشاركة أو النقل (تأمين، طرف خارجي)',
   'القبول مع الإفصاح']},
 {'t': 'دور المراجعة الداخلية', 'kids': [
   'تقييم تصميم عملية إدارة المخاطر وفعاليتها',
   'الاعتماد على سجل المخاطر مع التحقق',
   'عدم امتلاك المخاطر أو إدارتها',
   'الإبلاغ عن المخاطر غير المُدارة أو المقبولة بلا سلطة']},
]

s1 = [
 {'type':'p','t':'إدارة المخاطر ليست قائمة مخاطر في ملف، بل قرارات متكررة: ما المخاطر التي تهدد أهدافنا؟ أيها أهم؟ ماذا نفعل حيالها؟ ومن يقرر قبولها؟ المراجعة الداخلية لا تدير هذه العملية، بل تقيّمها: هل هي مصممة بشكل سليم، وهل تعمل فعلًا؟'},
 {'type':'p','t':'الفرق بين الخطر الكامن والمتبقي هو مقياس فعالية الضوابط. خطر كامن ١٠٠ مليون، وضوابط تخفضه إلى ١٥ مليونًا، يعني أن الضوابط تعمل بقوة؛ وإذا بقي ٩٠ مليونًا فالضوابط موجودة على الورق ولا تفعل شيئًا.'},
 {'type':'note','t':'قاعدة: المخاطرة تُقاس بالاحتمال × الأثر، لكن القرار يُتخذ بالمقارنة مع شهية المخاطر: الخطر نفسه قد يكون مقبولًا في شركة وغير مقبول في أخرى.'},
]

s2 = [
 {'type':'h','t':'١) أنواع المخاطر'},
 {'type':'table','title':'النوع، أمثلة، ومؤشر مبكر',
  'head':['النوع','أمثلة','مؤشر مبكر'],
  'rows':[
   ['استراتيجية','دخول سوق خاطئ، منتج لم يعد مطلوبًا','تراجع حصة السوق، فشل أهداف التوسع'],
   ['تشغيلية','خطأ في تنفيذ عملية، تعطل نظام، احتيال موظف','زيادة الأخطاء، تذاكر دعم مرتفعة'],
   ['مالية','سيولة، ائتمان العملاء، تغير أسعار الفائدة أو الصرف','تمديد أعمار المدينين، ارتفاع تكلفة التمويل'],
   ['امتثال','مخالفة نظامية أو ضريبية أو تعاقدية','ملاحظات الجهة التنظيمية، غرامات'],
   ['سمعة','حادث أو تحقيق سلبي في الإعلام','ارتفاع الشكاوى، تراجع الثقة'],
   ['بيئية واجتماعية','انبعاثات، مخالفات سلامة، شروط عمل','حوادث سلامة، تقارير استدامة سلبية']]},
 {'type':'h','t':'٢) الكامنة والمتبقية وشهية المخاطر'},
 {'type':'p','t':'المخاطرة الكامنة قياس قبل أي ضابط؛ المتبقية بعده. شهية المخاطر هي مقدار المخاطرة التي تقبلها المنشأة لتحقيق أهدافها، والحد المقبول هو ترجمتها إلى أرقام (مثل: خسارة تشغيلية لا تتجاوز ٠٫٥٪ من الإيرادات، أو عدم تجاوز ٣ أيام انقطاع). الشهية تُعتمد من المجلس، وتُستخدم في ترتيب المخاطر وفي قرار قبولها.'},
 {'type':'h','t':'٣) دورة إدارة المخاطر'},
 {'type':'ol','items':[
   'تحديد المخاطر: من الأهداف والعمليات والتجارب السابقة والمؤشرات.',
   'التقييم: احتمال × أثر، مع جودة البيانات المتاحة.',
   'الترتيب: مقارنة بالشهية والحدود وبين المخاطر.',
   'الاستجابة: تجنّب أو تخفيف أو مشاركة أو قبول.',
   'المتابعة والإبلاغ: مؤشرات، مراجعات، تقارير للمجلس.']},
 {'type':'h','t':'٤) الاستجابات الأربع'},
 {'type':'table','title':'الاستجابة ومتى تُستخدم',
  'head':['الاستجابة','المعنى','متى تُختار'],
  'rows':[
   ['التجنّب','إيقاف النشاط الذي يخلق الخطر','عندما يتجاوز الخطر الشهية ولا يمكن تخفيفه'],
   ['التخفيف','ضوابط تقلل الاحتمال أو الأثر','الأكثر شيوعًا، بشرط أن تكون التكلفة أقل من المنفعة'],
   ['المشاركة/النقل','تأمين، تعاقد مع طرف، تحالف','عندما يستطيع طرف آخر تحمل الخطر بكفاءة'],
   ['القبول','لا إجراء مع وعي وإفصاح','عندما يكون الخطر داخل الشهية أو التخفيف أغلى من الخطر']]},
 {'type':'h','t':'٥) دور المراجعة الداخلية'},
 {'type':'ul','items':[
   'تقييم تصميم عملية إدارة المخاطر: هل تشمل كل الأنواع والأهداف؟',
   'تقييم فعالية العملية: هل تُحدَّث المخاطر وتُتابع وتُبلَّغ؟',
   'التحقق من دقة سجل المخاطر بدليل مستقل، لا قبول ما كُتب.',
   'تحديد المخاطر غير المُدارة أو المقبولة بلا سلطة مخوّلة.',
   'عدم امتلاك المخاطر أو إدارة العملية، فهذا ينقل الوظيفة إلى الخط الأول.']},
]

s3 = [
 {'type':'p','t':'في الأسئلة، تُعطى مصفوفة أو سجل مخاطر، والمطلوب قرار. المفتاح أن تُقارن المخاطرة بالشهية وبالحد المقبول، ثم تختار الاستجابة الأنسب من حيث التكلفة والمنفعة، لا الاستجابة «الأقوى» دائمًا.'},
 {'type':'table','title':'كيف يُبنى الترتيب',
  'head':['الاحتمال × الأثر','الترتيب','الاستجابة النموذجية'],
  'rows':[
   ['مرتفع × مرتفع','حرج','تجنّب أو تخفيف فوري مع إبلاغ المجلس'],
   ['مرتفع × متوسط','عالٍ','تخفيف بضوابط كاشفة ومتابعة ربع سنوية'],
   ['متوسط × مرتفع','عالٍ','مشاركة (تأمين) مع تخفيف جزئي'],
   ['منخفض × مرتفع','متوسط','متابعة ومؤشرات إنذار'],
   ['منخفض × منخفض','منخفض','قبول مع مراجعة سنوية']]},
 {'type':'p','t':'خطأ شائع: اعتبار القبول ضعفًا. القبول قرار مشروع إذا كان داخل الشهية ومُوثقًا ومعتمدًا من صاحب السلطة. الخطأ هو القبول الصامت لمخاطرة تتجاوز الشهية.'},
]

s4 = [
 {'type':'p','t':'شركة لوجستية بإيرادات ٣٠٠ مليون ريال، شهية المخاطر المعتمدة: ألا تتجاوز الخسارة التشغيلية السنوية ٠٫٥٪ من الإيرادات (١٫٥ مليون ريال). سجل المخاطر يتضمن: تعطل مركز توزيع واحد (احتمال ٢٠٪، أثر ١٢ مليونًا)، سرقة شحنات (٣٠٪، ٢ مليون)، غرامة امتثال (١٠٪، ٣ ملايين)، وتوقف نظام التتبع (١٥٪، ٤ ملايين).'},
 {'type':'table','title':'السجل والخسارة المتوقعة',
  'head':['الخطر','الاحتمال','الأثر','الخسارة المتوقعة'],
  'rows':[
   ['تعطل مركز توزيع','٢٠٪','١٢٬٠٠٠٬٠٠٠','٢٬٤٠٠٬٠٠٠'],
   ['سرقة شحنات','٣٠٪','٢٬٠٠٠٬٠٠٠','٦٠٠٬٠٠٠'],
   ['غرامة امتثال','١٠٪','٣٬٠٠٠٬٠٠٠','٣٠٠٬٠٠٠'],
   ['توقف نظام التتبع','١٥٪','٤٬٠٠٠٬٠٠٠','٦٠٠٬٠٠٠']]},
 {'type':'calc','title':'المقارنة بالشهية وتكلفة التخفيف',
  'lines':[
   ['إجمالي الخسارة المتوقعة','٣٬٩٠٠٬٠٠٠ ريال'],
   ['حد الشهية السنوي (٠٫٥٪ × ٣٠٠ مليون)','١٬٥٠٠٬٠٠٠ ريال'],
   ['الفارق فوق الشهية','٢٬٤٠٠٬٠٠٠ ريال'],
   ['تكلفة مركز توزيع بديل (استجابة مشاركة/تخفيف)','٧٥٠٬٠٠٠ ريال سنويًا'],
   ['الخسارة المتوقعة بعد التخفيف','٤٨٠٬٠٠٠ ريال'],
   ['صافي المنفعة السنوية','١٬٩٢٠٬٠٠٠ − ٧٥٠٬٠٠٠ = ١٬١٧٠٬٠٠٠ ريال'],
   ['القرار','التخفيف مجدٍ اقتصاديًا ويُعيد المخاطر داخل الشهية']]},
 {'type':'p','t':'الصياغة: «إجمالي الخسارة المتوقعة ٣٫٩ مليون ريال مقابل حد شهية ١٫٥ مليون. تعطل المركز وحده يمثل ٦٢٪ من التعرض. مركز بديل بتكلفة ٧٥٠ ألفًا يخفض التعرض المتوقع ١٫٩٢ مليون، أي صافي منفعة ١٫١٧ مليون سنويًا».'},
 {'type':'note','t':'هذا هو نمط أسئلة الجزء الأول: رقم تعرض، رقم شهية، رقم تكلفة، ثم قرار. لا تحتاج معادلات معقدة.'},
]

s5 = [
 {'type':'ul','items':[
   'أنواع المخاطر الستة: استراتيجية، تشغيلية، مالية، امتثال، سمعة، بيئية واجتماعية.',
   'الكامنة قبل الضوابط، والمتبقية بعدها، والفرق يقيس فعالية الضابط.',
   'الشهية مقدار مقبول، والحد ترجمتها الرقمية، ويعتمدهما المجلس.',
   'الدورة: تحديد، تقييم، ترتيب، استجابة، متابعة وإبلاغ.',
   'الاستجابات: تجنّب، تخفيف، مشاركة/نقل، قبول.',
   'القبول مشروع داخل الشهية ومعتمد، وغير مشروع إذا تجاوزها بلا سلطة.']},
 {'type':'note','t':'أخطاء شائعة: حساب المخاطرة بالاحتمال فقط دون الأثر؛ قبول مخاطرة تتجاوز الشهية بصمت؛ اعتبار سجل المخاطر صحيحًا بلا تحقق؛ وتولّي المراجع إدارة المخاطر بدل تقييمها.'},
]

s6 = [
 {'type':'p','t':'إدارة المخاطر عملية مستمرة تحدد المخاطر وتقيسها وترتبها وتستجيب لها وتتابعها. أنواعها ستة، وقياسها بالاحتمال والأثر، وقرارها بالمقارنة بالشهية. المراجعة الداخلية تقيّم تصميم العملية وفعاليتها ولا تملك المخاطر.'},
 {'type':'ul','items':[
   'الكامن والمتبقي يقيسان فعالية الضوابط.',
   'الشهية تُعتمد من المجلس وتُترجم إلى حدود.',
   'الاستجابات الأربع تُختار بالتكلفة والمنفعة.',
   'القبول يحتاج سلطة وإفصاحًا.',
   'المراجع يتحقق من السجل ولا يقبله كما هو.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُقاس المخاطرة؟','الاحتمال × الأثر، مع جودة البيانات'],
   ['كيف يُقاس أثر الضابط؟','الفرق بين الخطر الكامن والمتبقي'],
   ['من يعتمد الشهية؟','المجلس'],
   ['متى يُقبل الخطر؟','داخل الشهية وباعتماد صاحب السلطة'],
   ['ماذا لو تجاوز الخطر الشهية بلا قرار؟','نتيجة للمراجعة ورفع للمجلس'],
   ['هل يدير المراجع المخاطر؟','لا؛ يقيّم العملية ويتحقق من دقتها']]},
]

ar['mcq'] = [
 {'q':'شركة تخفض خطرًا كامنًا من ١٠٠ مليون إلى ١٥ مليونًا بضوابط. ما الاستنتاج؟',
  'opts':['الضوابط ضعيفة',
          'الضوابط تخفض الخطر بنسبة كبيرة، وتُختبر فعاليتها للتأكد',
          'لا حاجة لاختبار الضوابط لأن الخطر متبقٍ منخفض',
          'الخطر الكامن غير مهم'],
  'a':1,
  'why':'الفرق بين الكامن والمتبقي يقيس أثر الضوابط تصميميًا، لكن الفعالية التشغيلية تحتاج اختبارًا مستقلًا. لا يُستنتج الضعف ولا يُفترض القوة.'},
 {'q':'ما الفرق بين شهية المخاطر وحد المخاطر؟',
  'opts':['لا فرق بينهما',
          'الشهية مقدار مقبول عام، والحد ترجمتها إلى سقف قابل للقياس',
          'الحد يعتمده المدير المالي والشهية يعتمدها المدقق',
          'الشهية تُقاس بالاحتمال فقط'],
  'a':1,
  'why':'الشهية مفهوم عام تعتمده المنشأة (المجلس)، والحدود ترجمتها الرقمية القابلة للقياس لكل نوع من المخاطر.'},
 {'q':'خطر باحتمال ٢٠٪ وأثر ١٢ مليونًا. ما الخسارة المتوقعة؟',
  'opts':['١٢ مليونًا','٢٬٤ مليون','٦ ملايين','٢٠٠ ألف'],
  'a':1,
  'why':'الخسارة المتوقعة = الاحتمال × الأثر = ٠٫٢٠ × ١٢٬٠٠٠٬٠٠٠ = ٢٬٤٠٠٬٠٠٠ ريال.'},
 {'q':'أي استجابة تناسب خطرًا يتجاوز الشهية ولا يمكن تخفيفه بضوابط؟',
  'opts':['القبول','التجنّب','المشاركة الجزئية','المتابعة فقط'],
  'a':1,
  'why':'عندما يتجاوز الخطر الشهية ولا يمكن تخفيفه، فالتجنّب (إيقاف النشاط) هو الاستجابة المباشرة، أو المشاركة إذا أمكن تحويل جزء كبير منه.'},
 {'q':'ما دور المراجعة الداخلية في إدارة المخاطر؟',
  'opts':['امتلاك المخاطر وإدارتها',
          'تقييم تصميم العملية وفعاليتها والتحقق من دقة سجل المخاطر',
          'اعتماد شهية المخاطر',
          'تنفيذ الضوابط المخففة'],
  'a':1,
  'why':'الدور تقييمي واستشاري لا تنفيذي. امتلاك المخاطر أو تنفيذ الضوابط يخرج الوظيفة من موقعها المستقل.'},
 {'q':'أي مما يلي يُعد خطر امتثال؟',
  'opts':['تراجع حصة السوق',
          'غرامة من الجهة التنظيمية لمخالفة نظامية',
          'توقف نظام تقني',
          'ارتفاع أسعار الفائدة'],
  'a':1,
  'why':'خطر الامتثال هو مخالفة القوانين واللوائح ومتطلبات الجهات التنظيمية. تراجع الحصة استراتيجي، والتوقف تشغيلي، والفائدة مالي.'},
 {'q':'شركة تقبل مخاطرة تتجاوز شهيتها المعتمدة دون قرار من المجلس. ما التصنيف؟',
  'opts':['قبول مشروع لأن الإدارة تملك القرار',
          'قبول غير مخوّل ويُعد نتيجة في المراجعة',
          'استجابة تخفيف',
          'خطأ في حساب الاحتمال'],
  'a':1,
  'why':'القبول المشروع يحتاج أن يكون داخل الشهية وباعتماد صاحب السلطة. تجاوز الشهية دون قرار مخوّل نتيجة تُبلَّغ للمجلس.'},
 {'q':'أي مؤشر يدل على أن عملية إدارة المخاطر تعمل فعليًا؟',
  'opts':['وجود سجل مخاطر مكتمل',
          'تحديث السجل دوريًا ومتابعة الاستجابات وإبلاغ المجلس بالمخاطر الحرجة',
          'عدد صفحات سياسة المخاطر',
          'وجود مدير مخاطر'],
  'a':1,
  'why':'الوثائق والهيكل لا تكفي؛ الفعالية تظهر في التحديث والمتابعة والإبلاغ، أي في أن العملية حيّة ومؤثرة في القرار.'},
]

en = {}
en['title'] = 'Risk management: types, cycle and responses'
en['sub'] = ('Part 1 · Section C — risk types (strategic, operational, financial, compliance, reputational, '
             'environmental and social), inherent versus residual risk, risk appetite and tolerance, the risk management '
             'cycle, the four responses (avoid, reduce, share, accept), and how internal audit assesses the process.')

en['tree'] = [
 {'t': 'Risk types', 'kids': [
   'Strategic: failure to achieve objectives',
   'Operational: process, people and system failures',
   'Financial: liquidity, credit, interest and currency',
   'Compliance: breach of laws and regulations',
   'Reputational: loss of public trust',
   'Environmental, social and sustainability']},
 {'t': 'Inherent versus residual', 'kids': [
   'Inherent before controls',
   'Residual after controls',
   'Control effectiveness is the difference']},
 {'t': 'Appetite and tolerance', 'kids': [
   'Appetite: the risk accepted to pursue objectives',
   'Tolerance: a measurable limit per risk type',
   'The link between appetite and strategy']},
 {'t': 'The risk management cycle', 'kids': [
   'Identify',
   'Assess likelihood and impact',
   'Prioritise',
   'Respond',
   'Monitor and report']},
 {'t': 'The four responses', 'kids': [
   'Avoid',
   'Reduce with controls',
   'Share or transfer (insurance, outsourcing)',
   'Accept with disclosure']},
 {'t': 'Internal audit’s role', 'kids': [
   'Assess the design and effectiveness of the process',
   'Use the risk register but verify it',
   'Do not own or manage risk',
   'Report unmanaged risk and unauthorised acceptance']},
]

en_s1 = [
 {'type':'p','t':'Risk management is not a list of risks in a file; it is a repeated set of decisions: which risks threaten our objectives, which matter most, what do we do about them, and who decides to accept them? Internal audit does not run this process, it assesses it: is it designed well, and does it work?'},
 {'type':'p','t':'The gap between inherent and residual risk measures control effectiveness. An inherent exposure of 100 million reduced by controls to 15 million means the controls are doing real work; if 90 million remains, the controls exist on paper and do nothing.'},
 {'type':'note','t':'Rule: risk is measured as likelihood × impact, but decisions are made against appetite: the same risk can be acceptable in one company and unacceptable in another.'},
]

en_s2 = [
 {'type':'h','t':'1) Risk types'},
 {'type':'table','title':'Type, examples and an early indicator',
  'head':['Type','Examples','Early indicator'],
  'rows':[
   ['Strategic','Wrong market entry, obsolete product','Market share decline, missed expansion targets'],
   ['Operational','Process error, system outage, employee fraud','Rising error rates, support ticket volume'],
   ['Financial','Liquidity, customer credit, interest and FX','Aging receivables, higher funding cost'],
   ['Compliance','Regulatory, tax or contractual breach','Regulator comments, fines'],
   ['Reputational','Incident or negative investigation in the media','Complaint volume, loss of trust'],
   ['Environmental and social','Emissions, safety breaches, labour conditions','Safety incidents, negative sustainability reports']]},
 {'type':'h','t':'2) Inherent, residual, appetite and tolerance'},
 {'type':'p','t':'Inherent risk is measured before any control; residual after. Risk appetite is the amount of risk the organization accepts in pursuing objectives, and tolerance is its translation into numbers (for example, operational loss not exceeding 0.5% of revenue, or no more than three days of downtime). Appetite is approved by the board and used both to prioritise and to decide acceptance.'},
 {'type':'h','t':'3) The risk management cycle'},
 {'type':'ol','items':[
   'Identify: from objectives, processes, past events and indicators.',
   'Assess: likelihood × impact, with the quality of available data.',
   'Prioritise: against appetite, tolerance and other risks.',
   'Respond: avoid, reduce, share or accept.',
   'Monitor and report: indicators, reviews, board reporting.']},
 {'type':'h','t':'4) The four responses'},
 {'type':'table','title':'Response and when it is used',
  'head':['Response','Meaning','When chosen'],
  'rows':[
   ['Avoid','Stop the activity that creates the risk','When the risk exceeds appetite and cannot be reduced'],
   ['Reduce','Controls that lower likelihood or impact','Most common, provided cost is below benefit'],
   ['Share / transfer','Insurance, contracting out, alliance','When another party can carry the risk more efficiently'],
   ['Accept','No action, with awareness and disclosure','When the risk sits inside appetite or reduction costs more than the risk']]},
 {'type':'h','t':'5) Internal audit’s role'},
 {'type':'ul','items':[
   'Assess the design of the process: does it cover all types and objectives?',
   'Assess effectiveness: are risks updated, monitored and reported?',
   'Verify the accuracy of the risk register with independent evidence rather than accepting what is written.',
   'Identify unmanaged risks and acceptances made without authority.',
   'Do not own risk or run the process, which would move the function into the first line.']},
]

en_s3 = [
 {'type':'p','t':'Questions give a matrix or a risk register and ask for a decision. The key is to compare the risk with appetite and tolerance, then choose the response that best balances cost and benefit, not the strongest response every time.'},
 {'type':'table','title':'How prioritisation is built',
  'head':['Likelihood × impact','Rating','Typical response'],
  'rows':[
   ['High × high','Critical','Avoid or reduce immediately, report to the board'],
   ['High × medium','High','Reduce with detective controls and quarterly monitoring'],
   ['Medium × high','High','Share (insurance) with partial reduction'],
   ['Low × high','Medium','Monitor with early-warning indicators'],
   ['Low × low','Low','Accept with annual review']]},
 {'type':'p','t':'A common mistake is treating acceptance as weakness. Acceptance is legitimate when inside appetite, documented and approved by the right authority. The failure is silent acceptance of a risk above appetite.'},
]

en_s4 = [
 {'type':'p','t':'A logistics company with SAR 300 million revenue has an approved appetite that annual operational loss should not exceed 0.5% of revenue (SAR 1.5 million). Its risk register includes: failure of one distribution centre (20% likelihood, SAR 12 million impact), shipment theft (30%, SAR 2 million), a compliance fine (10%, SAR 3 million) and tracking-system outage (15%, SAR 4 million).'},
 {'type':'table','title':'Register and expected loss',
  'head':['Risk','Likelihood','Impact','Expected loss'],
  'rows':[
   ['Distribution centre failure','20%','12,000,000','2,400,000'],
   ['Shipment theft','30%','2,000,000','600,000'],
   ['Compliance fine','10%','3,000,000','300,000'],
   ['Tracking-system outage','15%','4,000,000','600,000']]},
 {'type':'calc','title':'Appetite comparison and the cost of reduction',
  'lines':[
   ['Total expected loss','SAR 3,900,000'],
   ['Annual appetite limit (0.5% × SAR 300m)','SAR 1,500,000'],
   ['Excess above appetite','SAR 2,400,000'],
   ['Cost of a backup distribution centre (share/reduce)','SAR 750,000 a year'],
   ['Expected loss after reduction','SAR 480,000'],
   ['Net annual benefit','1,920,000 − 750,000 = SAR 1,170,000'],
   ['Decision','Reduction is economically justified and brings risk back inside appetite']]},
 {'type':'p','t':'Wording: “Total expected loss is SAR 3.9 million against an appetite limit of SAR 1.5 million. Distribution centre failure alone is 62% of the exposure. A backup centre costing SAR 750,000 reduces expected exposure by SAR 1.92 million, a net benefit of SAR 1.17 million a year.”'},
 {'type':'note','t':'That is the Part 1 question pattern: an exposure number, an appetite number, a cost number, then a decision. No heavy mathematics is required.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Six risk types: strategic, operational, financial, compliance, reputational, environmental and social.',
   'Inherent is before controls, residual after, and the difference measures control effectiveness.',
   'Appetite is the accepted level; tolerance is its numeric limit, approved by the board.',
   'The cycle: identify, assess, prioritise, respond, monitor and report.',
   'Responses: avoid, reduce, share or transfer, accept.',
   'Acceptance is legitimate inside appetite with authority; not legitimate above appetite without it.']},
 {'type':'note','t':'Common mistakes: scoring risk on likelihood alone; silently accepting risk above appetite; trusting the register without verification; and having internal audit manage risk instead of assessing it.'},
]

en_s6 = [
 {'type':'p','t':'Risk management is a continuous process that identifies, measures, prioritises, responds and monitors. There are six risk types, measurement is likelihood × impact, and the decision compares the risk with appetite. Internal audit assesses design and effectiveness and does not own risk.'},
 {'type':'ul','items':[
   'Inherent and residual risk measure control effectiveness.',
   'Appetite is board-approved and translated into tolerances.',
   'The four responses are chosen on cost and benefit.',
   'Acceptance needs authority and disclosure.',
   'The auditor verifies the register rather than accepting it.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is risk measured?','Likelihood × impact, with data quality in mind'],
   ['How is a control’s effect measured?','The difference between inherent and residual risk'],
   ['Who approves appetite?','The board'],
   ['When may a risk be accepted?','Inside appetite and with the authority’s approval'],
   ['What if risk exceeds appetite with no decision?','A finding, escalated to the board'],
   ['Does the auditor manage risk?','No; it assesses the process and verifies it']]},
]

en['mcq'] = [
 {'q':'A company reduces an inherent exposure from 100 million to 15 million through controls. What follows?',
  'opts':['The controls are weak',
          'The controls reduce the risk substantially, and their operation should be tested',
          'No testing is needed because residual risk is low',
          'The inherent risk is irrelevant'],
  'a':1,
  'why':'The inherent-to-residual gap shows design effect, but operating effectiveness still needs independent testing. Neither weakness nor strength is assumed.'},
 {'q':'What is the difference between risk appetite and risk tolerance?',
  'opts':['They are the same',
          'Appetite is the broad accepted level; tolerance translates it into a measurable limit',
          'Tolerance is approved by the CFO and appetite by the auditor',
          'Appetite is measured on likelihood only'],
  'a':1,
  'why':'Appetite is the overall level the organization (board) accepts, and tolerances are its measurable limits by risk type.'},
 {'q':'A risk has 20% likelihood and a SAR 12 million impact. What is the expected loss?',
  'opts':['SAR 12 million','SAR 2.4 million','SAR 6 million','SAR 200,000'],
  'a':1,
  'why':'Expected loss = likelihood × impact = 0.20 × 12,000,000 = SAR 2,400,000.'},
 {'q':'Which response fits a risk that exceeds appetite and cannot be reduced by controls?',
  'opts':['Accept','Avoid','Partial sharing','Monitor only'],
  'a':1,
  'why':'Where risk exceeds appetite and reduction is not feasible, avoiding the activity is the direct response, or sharing if a large part can be transferred.'},
 {'q':'What is internal audit’s role in risk management?',
  'opts':['Owning and managing risk',
          'Assessing the design and effectiveness of the process and verifying the register',
          'Approving risk appetite',
          'Operating the mitigating controls'],
  'a':1,
  'why':'The role is assessment and advice, not execution. Owning risk or operating controls takes the function out of its independent position.'},
 {'q':'Which of the following is a compliance risk?',
  'opts':['Declining market share',
          'A regulatory fine for breaching a rule',
          'A technology system outage',
          'Rising interest rates'],
  'a':1,
  'why':'Compliance risk is breaching laws, regulations and regulatory requirements. Market share is strategic, outage operational, interest rates financial.'},
 {'q':'A company accepts a risk above its approved appetite without a board decision. How is this classified?',
  'opts':['Legitimate acceptance because management decides',
          'Unauthorised acceptance and a finding',
          'A reduction response',
          'A likelihood calculation error'],
  'a':1,
  'why':'Legitimate acceptance requires being inside appetite with the authority’s approval. Exceeding appetite without a decision is a finding reported to the board.'},
 {'q':'Which indicator shows that risk management is actually working?',
  'opts':['A complete risk register',
          'Periodic updating, follow-through on responses and reporting of critical risks to the board',
          'The number of pages in the risk policy',
          'Having a risk manager in place'],
  'a':1,
  'why':'Documents and structure are not enough; effectiveness shows in updating, follow-through and reporting, meaning the process is alive and influences decisions.'},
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

d = {'slug':'c1-07','crumb_ar':'الجزء الأول · القسم ج · الموضوع ٧','crumb_en':'Part 1 · Section C · Topic 7',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-07.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
