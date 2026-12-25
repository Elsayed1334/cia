# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'قياس قيمة المراجعة الداخلية وأدائها'
ar['sub'] = ('الجزء الثالث · القسم د — ما معنى قيمة وظيفة المراجعة، وكيف تُقاس بمؤشرات مخرجات وأثر لا بأرقام '
             'شكلية، وكيف يُبنى تقرير قيمة للمجلس بأرقام قابلة للإسناد، وما مخاطر المبالغة في ادعاء التوفير '
             '(المعيار 12.2).')

ar['tree'] = [
 {'t': 'القيمة', 'kids': [
   'تأكيد + بصيرة + تحسين',
   'قيمة مُقدَّمة وقيمة مُدركة',
   'الأثر لا عدد المهام',
   'الإسناد قبل الادعاء']},
 {'t': 'المؤشرات', 'kids': [
   'مؤشرات مخرجات (عدد، وقت)',
   'مؤشرات أثر (خسائر مُتفادى، تحسين)',
   'رضا أصحاب المصلحة',
   'تكلفة الساعة والقيمة مقابل التكلفة']},
 {'t': 'التقرير', 'kids': [
   'تقرير قيمة سنوي للمجلس',
   'أمثلة موثقة لا عموميات',
   'مقارنة بالتكلفة',
   'إفصاح عن حدود القياس']},
 {'t': 'المخاطر', 'kids': [
   'ادعاء توفير بلا إسناد',
   'قياس الشكل لا الأثر',
   'الاعتماد على الرضا وحده',
   'مقارنة غير عادلة']},
]

s1 = [
 {'type':'p','t':'القيمة ليست عدد التقارير ولا عدد التوصيات. القيمة هي ما تغيّر بسبب عملنا: خطر أُزيل، خسارة مُنعت، قرار تحسّن، ثقة المجلس زادت. وعدد المهام مخرج، والأثر نتيجة، والاختبار يميّز بينهما.'},
 {'type':'p','t':'لكن القيمة أيضًا ليست ادعاءً. «وفّرنا ٥ ملايين» بلا إسناد يضعف مصداقية الوظيفة أمام المجلس أكثر من عدم ذكر الرقم. الطريقة المهنية: أثر موثق، وسلسلة إسناد واضحة، وإفصاح عن حدود القياس.'},
 {'type':'note','t':'قاعدة: القياس يبدأ من الأثر لا من العدد، والرقم بلا إسناد أضعف من لا رقم.'},
]

s2 = [
 {'type':'h','t':'١) أنواع القيمة'},
 {'type':'table','title':'ثلاث قيم',
  'head':['النوع','مثال'],
  'rows':[
   ['تأكيد','رأي مستقل يُمكّن المجلس من الاعتماد على الضوابط'],
   ['بصيرة','تحليل يكشف خطرًا أو فرصة لم تكن مرئية'],
   ['تحسين','توصية نفّذت فأزالت خسارة أو رفعت كفاءة']]},
 {'type':'p','t':'الوظيفة التي تنتج تأكيدًا فقط تُقاس بعدد المهام؛ والوظيفة التي تنتج بصيرة وتحسينًا تُقاس بما تغيّر. والفرق يظهر في تقرير القيمة: الأول قائمة أنشطة، والثاني حالات محددة.'},
 {'type':'h','t':'٢) لوحة مؤشرات متوازنة'},
 {'type':'table','title':'أربعة أوجه',
  'head':['الوجه','أمثلة'],
  'rows':[
   ['أصحاب المصلحة','رضا، طلبات متكررة، حضور في اللجان'],
   ['العمليات الداخلية','إنجاز الخطة، زمن الدورة، جودة التوثيق'],
   ['القدرات','تدريب، شهادات، استخدام التحليلات'],
   ['المالي','تكلفة الساعة، القيمة مقابل التكلفة']]},
 {'type':'p','t':'التوازن مهم: وظيفة سريعة لكن جودة توثيقها ضعيفة ليست ناجحة، ووظيفة عالية الجودة لكنها بطيئة تفقد التوقيت. واللوحة تُقرأ معًا لتُظهر المقايضات.'},
 {'type':'h','t':'٣) الأثر وكيف يُسند'},
 {'type':'ul','items':[
   'خسارة مُتفادة: قيمة معاملة أو مخالفة كانت ستحدث لولا الإجراء.',
   'استرداد فعلي: مبلغ أُعيد بعد كشف.',
   'كفاءة: ساعات أو تكلفة أُزيلت من عملية.',
   'تجنّب غرامة أو مخالفة تنظيمية.',
   'قرار تغيّر: مشروع أُلغي أو عُدّل بعد نتيجة.']},
 {'type':'p','t':'الإسناد يحتاج سلسلة: النتيجة، والدليل، والدور. مثال: «كشف ٤٢ أمر شراء بلا اعتماد بقيمة ٤٢٠ ألفًا، وأُوقف الصرف، وأُضيف ضابط اعتماد إلكتروني» — هنا الرقم مسند إلى حالة موثقة، لا إلى تقدير.'},
 {'type':'h','t':'٤) تقرير القيمة للمجلس'},
 {'type':'table','title':'ما يشمله',
  'head':['العنصر','المحتوى'],
  'rows':[
   ['التغطية','ما غُطي من مخاطر عالية وما لم يُغطَّ'],
   ['الأثر','حالات موثقة بأرقام مسندة'],
   ['الجودة','نتائج التقييم الداخلي والخارجي'],
   ['الكفاءة','تكلفة الساعة وزمن الدورة'],
   ['الحدود','ما لا يمكن قياسه وإفصاح عن التقديرات']]},
]

s3 = [
 {'type':'p','t':'الأسئلة تُعطى كمؤشر أو ادعاء قيمة. المفتاح: هل الرقم مسند إلى حالة موثقة؟ وهل يقيس أثرًا أم مخرجًا؟ وهل هناك إفصاح عن حدود القياس؟'},
 {'type':'table','title':'الموقف والقرار',
  'head':['الموقف','القرار'],
  'rows':[
   ['«وفّرنا ٥ ملايين» بلا دليل','حذف الادعاء أو إسناده بحالات موثقة'],
   ['مؤشر واحد ممتاز والبقية متراجعة','قراءة اللوحة معًا وإفصاح عن المقايضة'],
   ['طلب المجلس قياس القيمة','تقرير قيمة بأثر مسند وتكلفة ومقارنة'],
   ['رضا عالٍ مع تغطية مخاطر منخفضة','إعادة توجيه نحو المخاطر لا الاحتفاء بالرضا'],
   ['أثر تحقّق بعد سنة من التوصية','توثيقه كقيمة متحققة لا متوقعة'],
   ['مقارنة مع وظيفة أخرى بموارد مختلفة','مقارنة عادلة بالسياق أو الامتناع']]},
 {'type':'p','t':'في أسئلة «كيف تُقاس القيمة؟» الجواب: بأثر مسند ومؤشرات متوازنة مع إفصاح، لا بعدد المهام. وفي أسئلة «ما خطر ادعاء التوفير؟» الجواب: فقدان المصداقية أمام المجلس.'},
]

s4 = [
 {'type':'p','t':'وظيفة مراجعة داخلية تكلفتها السنوية ١٫٢ مليون ريال. في تقرير القيمة: استرداد فعلي ٤٥٠ ألفًا، خسائر مُتفادة موثقة ٨٠٠ ألف، كفاءة محققة ٣٢٠ ألفًا، وتغطية ٨٨٪ من المخاطر العالية، وزمن دورة ٣٨ يومًا، ورضا ٤٫٢ من ٥.'},
 {'type':'calc','title':'القيمة مقابل التكلفة',
  'lines':[
   ['تكلفة الوظيفة السنوية','١٬٢٠٠٬٠٠٠ ريال'],
   ['استرداد فعلي','٤٥٠٬٠٠٠'],
   ['خسائر مُتفادة موثقة','٨٠٠٬٠٠٠'],
   ['كفاءة محققة','٣٢٠٬٠٠٠'],
   ['إجمالي الأثر المسند','١٬٥٧٠٬٠٠٠ ريال'],
   ['القيمة مقابل التكلفة','١٫٣١ لكل ريال'],
   ['تغطية المخاطر العالية','٨٨٪'],
   ['زمن الدورة','٣٨ يومًا'],
   ['ملاحظة الإفصاح','الخسائر المتفادة تقديرية مبنية على حالات موثقة، وليست نقدًا محققًا']]},
 {'type':'note','t':'الفرق بين «استرداد فعلي» و«خسارة مُتفادة» يجب أن يظهر في التقرير: خلطهما يجعل الرقم يبدو أقوى مما هو، ثم ينهار عند أول سؤال من المجلس.'},
]

s5 = [
 {'type':'ul','items':[
   'القيمة = تأكيد + بصيرة + تحسين.',
   'المخرج غير الأثر.',
   'اللوحة المتوازنة تُقرأ معًا.',
   'الإسناد سلسلة: نتيجة ودليل ودور.',
   'الاسترداد الفعلي يُفصل عن الخسارة المتفادة.',
   'الإفصاح عن حدود القياس شرط مصداقية.',
   'المقارنات تكون عادلة بالسياق.',
   'تقرير القيمة سنوي ويُعرض على المجلس.']},
 {'type':'note','t':'أخطاء شائعة: قياس عدد المهام كقيمة؛ ادعاء توفير بلا إسناد؛ الاعتماد على رضا أصحاب المصلحة وحده؛ ومقارنة وظيفة صغيرة بوظيفة كبيرة بلا سياق.'},
]

s6 = [
 {'type':'p','t':'قيمة الوظيفة تُقاس بما تغيّر: خطر أُزيل، خسارة مُنعت، قرار تحسّن. وتُعرض بلوحة مؤشرات متوازنة وأثر مسند وتكلفة، مع إفصاح واضح عن التقديرات وحدود القياس. الرقم المسند يبني الثقة، والرقم المبالغ فيه يهدمها.'},
 {'type':'ul','items':[
   'الأثر قبل العدد.',
   'التوازن بين الجودة والسرعة والتكلفة.',
   'الإسناد شرط الرقم.',
   'الإفصاح شرط المصداقية.',
   'الرضا وحده ليس قيمة.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['كيف تُقاس القيمة؟','بأثر مسند ومؤشرات متوازنة مع إفصاح'],
   ['ما الفرق بين المخرج والأثر؟','المخرج ما أنجزناه، والأثر ما تغيّر'],
   ['ما شرط ذكر رقم توفير؟','سلسلة إسناد إلى حالة موثقة'],
   ['كيف يُعرض تقرير القيمة؟','سنويًا للمجلس مع التكلفة والحدود'],
   ['ما المؤشر الأخطر إن استُخدم وحده؟','رضا أصحاب المصلحة أو عدد التوصيات'],
   ['متى تُرفض المقارنة؟','عند اختلاف الموارد والسياق بلا تعديل']]},
 {'type':'table','title':'صيغ سريعة',
  'head':['الصيغة','الحساب'],
  'rows':[
   ['القيمة مقابل التكلفة','إجمالي الأثر المسند ÷ تكلفة الوظيفة'],
   ['نسبة التغطية','المخاطر العالية المغطاة ÷ إجمالي العالية'],
   ['نسبة الإغلاق','التوصيات المغلقة ÷ المستحقة'],
   ['تكلفة الساعة','تكلفة الوظيفة ÷ الساعات المنتجة']]},
]

en = {}
en['title'] = 'Measuring the value and performance of internal audit'
en['sub'] = ('Part 3 · Section D — what the function’s value means, how it is measured with output and impact '
             'measures rather than decorative numbers, how a value report for the board is built on attributable '
             'figures, and the risk of overclaiming savings (Standard 12.2).')

en['tree'] = [
 {'t': 'Value', 'kids': [
   'Assurance + insight + improvement',
   'Delivered value and perceived value',
   'Impact, not engagement counts',
   'Attribution before claims']},
 {'t': 'Measures', 'kids': [
   'Output measures (counts, time)',
   'Impact measures (losses avoided, improvement)',
   'Stakeholder satisfaction',
   'Cost per hour and value for cost']},
 {'t': 'The report', 'kids': [
   'An annual value report to the board',
   'Documented cases, not generalities',
   'Comparison with cost',
   'Disclosure of measurement limits']},
 {'t': 'Risks', 'kids': [
   'Claiming savings with no attribution',
   'Measuring form instead of impact',
   'Relying on satisfaction alone',
   'Unfair comparisons']},
]

en_s1 = [
 {'type':'p','t':'Value is not the number of reports or recommendations. Value is what changed because of the work: a risk removed, a loss prevented, a decision improved, the board’s confidence raised. Engagement counts are output; change is impact, and the test separates them.'},
 {'type':'p','t':'Value is also not a claim. “We saved five million” with no attribution damages the function’s credibility before the board more than leaving the number out. The professional route is documented impact, a clear attribution chain, and disclosure of measurement limits.'},
 {'type':'note','t':'Rule: measurement starts from impact, not counts, and a number without attribution is weaker than no number.'},
]

en_s2 = [
 {'type':'h','t':'1) Three kinds of value'},
 {'type':'table','title':'Three values',
  'head':['Kind','Example'],
  'rows':[
   ['Assurance','An independent conclusion the board can rely on'],
   ['Insight','Analysis that reveals a risk or opportunity not previously seen'],
   ['Improvement','A recommendation implemented that removed a loss or raised efficiency']]},
 {'type':'p','t':'A function producing assurance only is measured by engagement counts; one producing insight and improvement is measured by what changed. The difference shows in the value report: the first is a list of activities, the second is specific cases.'},
 {'type':'h','t':'2) A balanced scorecard'},
 {'type':'table','title':'Four perspectives',
  'head':['Perspective','Examples'],
  'rows':[
   ['Stakeholders','Satisfaction, repeat requests, presence at committees'],
   ['Internal process','Plan completion, cycle time, documentation quality'],
   ['Capability','Training, certifications, use of analytics'],
   ['Financial','Cost per hour, value for cost']]},
 {'type':'p','t':'Balance matters: a fast function with weak documentation is not successful, and a high-quality but slow function loses timeliness. The scorecard is read together to expose the trade-offs.'},
 {'type':'h','t':'3) Impact and how it is attributed'},
 {'type':'ul','items':[
   'Loss avoided: the value of a transaction or breach that would have occurred without the action.',
   'Actual recovery: money returned after detection.',
   'Efficiency: hours or cost removed from a process.',
   'A fine or regulatory breach avoided.',
   'A decision changed: a project cancelled or altered after the finding.']},
 {'type':'p','t':'Attribution needs a chain: the result, the evidence and the role. For example: “42 purchase orders without approval totalling SAR 420,000 were found, payment was stopped, and electronic approval was added.” Here the number attaches to a documented case, not an estimate.'},
 {'type':'h','t':'4) The value report to the board'},
 {'type':'table','title':'What it contains',
  'head':['Element','Content'],
  'rows':[
   ['Coverage','Which high risks were covered and which were not'],
   ['Impact','Documented cases with attributable figures'],
   ['Quality','Internal and external assessment results'],
   ['Efficiency','Cost per hour and cycle time'],
   ['Limits','What cannot be measured, with estimates disclosed']]},
]

en_s3 = [
 {'type':'p','t':'Questions arrive as a measure or a value claim. The key: is the figure tied to a documented case, does it measure impact or output, and are the limits of measurement disclosed?'},
 {'type':'table','title':'Situation and decision',
  'head':['Situation','Decision'],
  'rows':[
   ['“We saved five million” with no evidence','Remove the claim or attribute it to documented cases'],
   ['One excellent measure and the rest declining','Read the scorecard together and disclose the trade-off'],
   ['The board asks for a value measure','A value report with attributed impact, cost and comparison'],
   ['High satisfaction with low risk coverage','Redirect toward risk rather than celebrate satisfaction'],
   ['An impact realised a year after the recommendation','Record it as realised value, not forecast'],
   ['A comparison with a differently resourced function','Compare fairly by context, or decline']]},
 {'type':'p','t':'On how value is measured, the answer is attributed impact and balanced measures with disclosure, not engagement counts. On the risk of claiming savings, the answer is losing credibility with the board.'},
]

en_s4 = [
 {'type':'p','t':'A function costs SAR 1.2 million a year. Its value report shows actual recoveries of SAR 450,000, documented losses avoided of SAR 800,000, realised efficiency of SAR 320,000, 88% high-risk coverage, a 38-day cycle time and satisfaction of 4.2 out of 5.'},
 {'type':'calc','title':'Value against cost',
  'lines':[
   ['Annual cost of the function','SAR 1,200,000'],
   ['Actual recoveries','SAR 450,000'],
   ['Documented losses avoided','SAR 800,000'],
   ['Realised efficiency','SAR 320,000'],
   ['Total attributable impact','SAR 1,570,000'],
   ['Value for cost','1.31 per riyal'],
   ['High-risk coverage','88%'],
   ['Cycle time','38 days'],
   ['Disclosure note','Losses avoided are estimates based on documented cases, not cash realised']]},
 {'type':'note','t':'The difference between an actual recovery and a loss avoided must show in the report: mixing them makes the figure look stronger than it is, and it collapses at the board’s first question.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Value = assurance + insight + improvement.',
   'Output is not impact.',
   'The balanced scorecard is read together.',
   'Attribution is a chain: result, evidence and role.',
   'Actual recovery is separated from loss avoided.',
   'Disclosure of measurement limits is a credibility requirement.',
   'Comparisons must be fair to context.',
   'The value report is annual and goes to the board.']},
 {'type':'note','t':'Common mistakes: treating engagement counts as value; claiming savings without attribution; relying on stakeholder satisfaction alone; and comparing a small function with a large one without context.'},
]

en_s6 = [
 {'type':'p','t':'The function’s value is measured by what changed: a risk removed, a loss prevented, a decision improved. It is presented with a balanced scorecard, attributed impact and cost, and a clear disclosure of estimates and measurement limits. An attributable number builds trust; an inflated one destroys it.'},
 {'type':'ul','items':[
   'Impact before counts.',
   'Balance quality, speed and cost.',
   'Attribution is the price of a number.',
   'Disclosure is the price of credibility.',
   'Satisfaction alone is not value.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['How is value measured?','Attributed impact and balanced measures with disclosure'],
   ['What separates output from impact?','Output is what we did; impact is what changed'],
   ['What is required to state a saving?','An attribution chain to a documented case'],
   ['How is the value report presented?','Annually to the board, with cost and limits'],
   ['Which single measure is most dangerous alone?','Stakeholder satisfaction or recommendation counts'],
   ['When is a comparison refused?','When resources and context differ without adjustment']]},
 {'type':'table','title':'Quick formulas',
  'head':['Formula','Calculation'],
  'rows':[
   ['Value for cost','Total attributable impact ÷ function cost'],
   ['Coverage ratio','High risks covered ÷ total high risks'],
   ['Closure rate','Recommendations closed ÷ due'],
   ['Cost per hour','Function cost ÷ productive hours']]},
]

mcq_ar = [
 {'q':'ما أفضل تعريف لقيمة وظيفة المراجعة؟',
  'opts':['عدد التقارير','ما تغيّر بسبب العمل: خطر أُزيل أو خسارة مُنعت أو قرار تحسّن','عدد التوصيات','حجم الفريق'],
  'a':1,
  'why':'القيمة أثر لا نشاط؛ عدد المهام مخرج، والأثر هو ما يُقاس.'},
 {'q':'ما خطر ادعاء توفير بلا إسناد؟',
  'opts':['لا خطر','فقدان المصداقية أمام المجلس','زيادة الميزانية','تحسين الصورة'],
  'a':1,
  'why':'الرقم غير المسند ينهار عند أول سؤال، ويضعف ثقة المجلس في كل أرقام الوظيفة.'},
 {'q':'ما الفرق بين الاسترداد الفعلي والخسارة المتفادة؟',
  'opts':['لا فرق','الاسترداد نقد محقق والخسارة المتفادة تقدير لحالة موثقة','الخسارة المتفادة أدق','الاسترداد تقديري'],
  'a':1,
  'why':'الخلط بينهما يضخّم الرقم؛ الإفصاح يفصل المحقق عن التقديري.'},
 {'q':'رضا أصحاب المصلحة ٤٫٥ مع تغطية مخاطر عالية ٤٥٪ يعني:',
  'opts':['نجاحًا كاملًا','اختلالًا في التوجيه نحو المخاطر','خطأ قياس','زيادة مهام'],
  'a':1,
  'why':'اللوحة تُقرأ معًا؛ الرضا العالي مع تغطية منخفضة يعني أن الوظيفة محبوبة لكنها لا تغطي الخطر.'},
 {'q':'ما فائدة اللوحة المتوازنة؟',
  'opts':['تجميل التقرير','إظهار المقايضات بين الجودة والسرعة والتكلفة والقدرات','تقليل عدد المؤشرات','إرضاء المجلس'],
  'a':1,
  'why':'اللوحة تمنع تحسين مؤشر على حساب آخر وتُظهر المقايضة بوضوح.'},
 {'q':'كيف يُسند أثر موثق؟',
  'opts':['بتقدير الخبير','بسلسلة: النتيجة والدليل والدور','بمقارنة مع شركة أخرى','بموافقة الإدارة'],
  'a':1,
  'why':'الإسناد يحتاج حالة موثقة ودليلًا ودورًا واضحًا للوظيفة في التغيير.'},
 {'q':'ما الذي يجب أن يظهر في تقرير القيمة؟',
  'opts':['الأرقام الإيجابية فقط','التغطية والأثر والجودة والكفاءة وحدود القياس','أسماء المقصرين','عدد الاجتماعات'],
  'a':1,
  'why':'الإفصاح عن الحدود والتغطية غير الكاملة جزء من المصداقية لا نقطة ضعف.'},
 {'q':'متى تُرفض المقارنة مع وظيفة أخرى؟',
  'opts':['عندما تكون أفضل','عند اختلاف الموارد والسياق بلا تعديل','عندما تكون أصغر','عندما تكون حكومية'],
  'a':1,
  'why':'المقارنة بلا تعديل سياقي مضللة، والامتناع عنها أصدق من رقم مضلل.'},
]

en_mcq = [
 {'q':'What best defines the function’s value?',
  'opts':['Number of reports','What changed because of the work: a risk removed, a loss prevented, a decision improved','Number of recommendations','Team size'],
  'a':1,
  'why':'Value is impact, not activity; engagement counts are output, and impact is what is measured.'},
 {'q':'What is the risk of claiming savings without attribution?',
  'opts':['None','Losing credibility with the board','A larger budget','A better image'],
  'a':1,
  'why':'An unattributed figure collapses at the first question and weakens trust in all the function’s numbers.'},
 {'q':'What separates an actual recovery from a loss avoided?',
  'opts':['Nothing','A recovery is realised cash; a loss avoided is an estimate on a documented case','Losses avoided are more precise','Recoveries are estimates'],
  'a':1,
  'why':'Mixing them inflates the figure; disclosure separates the realised from the estimated.'},
 {'q':'Satisfaction at 4.5 with 45% high-risk coverage means:',
  'opts':['Complete success','Misdirected targeting','A measurement error','More engagements'],
  'a':1,
  'why':'The scorecard is read together; high satisfaction with low coverage means a well-liked function that is not covering risk.'},
 {'q':'What is the use of a balanced scorecard?',
  'opts':['Report decoration','Exposing trade-offs among quality, speed, cost and capability','Reducing the number of measures','Board appeasement'],
  'a':1,
  'why':'The scorecard prevents improving one measure at another’s expense and shows the trade-off clearly.'},
 {'q':'How is a documented impact attributed?',
  'opts':['By expert estimate','Through a chain: result, evidence and role','By comparing with another company','By management approval'],
  'a':1,
  'why':'Attribution needs a documented case, evidence, and a clear role for the function in the change.'},
 {'q':'What must a value report show?',
  'opts':['Only positive figures','Coverage, impact, quality, efficiency and measurement limits','Names of underperformers','Meeting counts'],
  'a':1,
  'why':'Disclosing limits and incomplete coverage is part of credibility, not a weakness.'},
 {'q':'When is a comparison with another function refused?',
  'opts':['When it performs better','When resources and context differ without adjustment','When it is smaller','When it is public sector'],
  'a':1,
  'why':'An unadjusted comparison misleads, and declining it is more honest than a misleading number.'},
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

d = {'slug':'c3-08','crumb_ar':'الجزء الثالث · القسم د · الموضوع ٨','crumb_en':'Part 3 · Section D · Topic 8',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c3-08.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
