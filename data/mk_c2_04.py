# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'مصادر المعلومات وجودة الدليل'
ar['sub'] = ('الجزء الثاني · القسم ب — كيف تُحدد مصادر المعلومات المناسبة (مقابلات، ملاحظة، سير إجرائي، تحليل بيانات، وثائق)، '
             'وكيف يُقيَّم الدليل من حيث الملاءمة والكفاية والموثوقية، وما الذي يجعل الدليل مقنعًا لشخص مختص '
             '(المعايير 14.1 و14.2).')

ar['tree'] = [
 {'t': 'مصادر المعلومات', 'kids': [
   'مقابلات واستقصاء',
   'ملاحظة مباشرة',
   'سير إجرائي',
   'وثائق وسجلات',
   'تحليل بيانات وأنظمة',
   'مصادر خارجية وتأكيدات']},
 {'t': 'خصائص الدليل الجيد', 'kids': [
   'ملاءمة للهدف',
   'كفاية (كمًّا)',
   'موثوقية (مصدر ومصداقية)',
   'حداثة',
   'قابلية التحقق']},
 {'t': 'ترتيب الموثوقية', 'kids': [
   'دليل من مصدر مستقل خارجي',
   'دليل أصلي من نظام محمي',
   'دليل داخلي غير مدقق',
   'شهادة شفهية']},
 {'t': 'معايير التقييم والتوثيق', 'kids': [
   'دليل يسمح لشخص مختص بالوصول لنفس الاستنتاج',
   'توثيق المصدر والتاريخ والغرض',
   'ربط الدليل بالنتيجة',
   'حفظ الملف']},
]

s1 = [
 {'type':'p','t':'المهمة تقوم على دليل، لا على انطباع. الدليل ليس أي شيء تجده، بل معلومة ملاءمة للهدف، وكافية كمًّا، وموثوقة المصدر. ثلاث خصائص تُسأل عنها معًا: دليل موثوق لكنه غير ملائم لا يفيد، ودليل ملائم لكنه غير كافٍ لا يدعم استنتاجًا، ودليل كافٍ من مصدر ضعيف لا يقنع أحدًا.'},
 {'type':'p','t':'ترتيب الموثوقية يتكرر في الامتحان: دليل من مصدر مستقل خارجي (كشف بنكي، تأكيد مورد) أقوى من دليل داخلي، ودليل أصلي من نظام محمي أقوى من ملخص أعده شخص، والشهادة الشفهية أضعف الأدلة لأنها تعتمد على الذاكرة والمصلحة.'},
 {'type':'note','t':'قاعدة: اسأل دائمًا «من أنتج هذا الدليل، وهل يملك مصلحة في النتيجة، وهل يمكن الحصول عليه من مصدر آخر؟» — هذه الأسئلة الثلاثة تكفي للحكم على معظم الأدلة.'},
]

s2 = [
 {'type':'h','t':'١) مصادر المعلومات وكيف تُستخدم'},
 {'type':'table','title':'المصدر، ما يقدمه، وحدوده',
  'head':['المصدر','ما يقدمه','حدوده'],
  'rows':[
   ['مقابلة','فهم العملية والتفسيرات','ذاكرة ومصلحة، تحتاج تأكيدًا'],
   ['استقصاء','رأي مجموعة واسعة','صياغة الأسئلة وتحيز الاستجابة'],
   ['ملاحظة','السلوك الفعلي','وقت محدود وتأثير الملاحظة'],
   ['سير إجرائي','فهم التدفق ونقاط الخطر','حالة واحدة'],
   ['وثائق وسجلات','إثبات التنفيذ','قابلة للتعديل إن لم تكن محمية'],
   ['تحليل بيانات','أنماط على مستوى المجتمع','جودة البيانات وتنظيفها'],
   ['مصادر خارجية','تأكيد مستقل','توقيت وتكلفة وحدود الوصول']]},
 {'type':'h','t':'٢) خصائص الدليل: ملاءمة وكفاية وموثوقية'},
 {'type':'p','t':'الملاءمة: هل الدليل يتعلق بالهدف المحدد؟ عينة أسعار من مورد واحد لا تُثبت أن المنافسة تعمل في كل المشتريات. الكفاية: هل الكمية كافية لدعم الاستنتاج؟ ثلاث حالات لا تمثل ٤٠٠ معاملة. الموثوقية: هل المصدر يملك مصلحة؟ هل السجل محمي من التعديل؟ هل يمكن تأكيده من جهة أخرى؟'},
 {'type':'table','title':'ترتيب الموثوقية عمليًا',
  'head':['الدليل','الموثوقية','السبب'],
  'rows':[
   ['تأكيد مباشر من مورد','عالية','مصدر مستقل عن المنشأة'],
   ['كشف حساب بنكي','عالية','طرف خارجي'],
   ['سجل نظام محمي','عالية إلى متوسطة','يعتمد على ضوابط الحماية'],
   ['فاتورة داخلية','متوسطة','قابلة للتعديل وليست مستقلة'],
   ['محضر مقابلة','متوسطة','شهادة تحتاج تقاطعًا'],
   ['ملخص أعده الموظف','منخفضة','غير أصلي وغير مستقل']]},
 {'type':'h','t':'٣) ما يجعل الدليل مقنعًا لشخص مختص'},
 {'type':'p','t':'المعيار يطلب دليلًا يسمح لشخص مختص ومطلع أن يصل إلى نفس الاستنتاج. الاختبار العملي: هل يمكن لمراجع آخر أن يأخذ ملفك ويصل للنتيجة بلا سؤالك؟ إذا احتاج شرحك الشفهي ليقتنع، فالتوثيق ناقص. الملف الجيد يذكر المصدر، والتاريخ، وكيف حُصل على الدليل، وكيف يرتبط بالنتيجة.'},
 {'type':'h','t':'٤) التوفيق بين الأدلة المتعارضة'},
 {'type':'ul','items':[
   'لا تتجاهل الدليل المعارض؛ وثّقه وناقشه.',
   'ابحث عن مصدر أكثر استقلالية لحسم التعارض.',
   'افحص احتمال أن أحد الدليلين قديم أو ناقص النطاق.',
   'إذا بقي التعارض جوهريًا، اذكر ذلك في التقرير بدلًا من اختيار الرواية الأسهل.']},
]

s3 = [
 {'type':'p','t':'في الأسئلة يُعطى دليل ويُطلب تقييمه. الترتيب: ما الهدف؟ هل الدليل ملائم له؟ من أنتج الدليل؟ هل يوجد مصدر أكثر استقلالية؟ وهل الكمية كافية؟ الجواب النموذجي يضيف إجراءً محددًا: طلب تأكيد خارجي، أو توسيع العينة، أو الحصول على السجل الأصلي.'},
 {'type':'table','title':'الموقف والإجراء المناسب',
  'head':['الموقف','الإجراء'],
  'rows':[
   ['الموظف قدّم ملخصًا بدل المستند','طلب المستند الأصلي أو نسخة من النظام'],
   ['شهادة شفهية عن إجراء','طلب دليل تنفيذ (توقيع، سجل، بريد)'],
   ['دليل داخلي فقط','طلب تأكيد خارجي من طرف مستقل'],
   ['عينة صغيرة لاستنتاج عام','توسيع العينة أو تحليل المجتمع'],
   ['تعارض بين تقريرين','فحص الفترة والمصدر وتحديد الأكثر استقلالية']]},
]

s4 = [
 {'type':'p','t':'مهمة مراجعة مصاريف السفر: الفريق جمع ١٢ مطالبة، وقابل ثلاثة موظفين، وحصل على ملخص من قسم المالية يقول إن «جميع المطالبات معتمدة». لا يوجد سجل للنظام، والسياسة تحدد سقفًا يوميًا ٨٠٠ ريال.'},
 {'type':'table','title':'الدليل وجودته',
  'head':['الدليل','الملاءمة','الموثوقية','ما يلزم'],
  'rows':[
   ['١٢ مطالبة','جزئية','متوسطة','عينة أكبر أو كل المجتمع'],
   ['٣ مقابلات','تفسيرية','منخفضة','تأكيد بمستندات'],
   ['ملخص المالية','عام','منخفضة','سجلات أصلية أو تقرير نظام'],
   ['السياسة','عالية','عالية','مرجع الحكم']]},
 {'type':'calc','title':'حجم العينة والمجتمع',
  'lines':[
   ['عدد مطالبات السفر في الفترة','٤٨٠ مطالبة'],
   ['العينة الحالية','١٢ (٢٫٥٪)'],
   ['العينة المقترحة لمخاطرة متوسطة','٦٠ مطالبة (١٢٫٥٪)'],
   ['قيمة المجتمع','١٬٤٤٠٬٠٠٠ ريال'],
   ['قيمة العينة الحالية','٣٦٬٠٠٠ ريال'],
   ['قيمة العينة المقترحة','١٨٠٬٠٠٠ ريال'],
   ['القرار','توسيع العينة وطلب تقرير نظام لكل المطالبات فوق السقف']]},
 {'type':'note','t':'لاحظ أن المشكلة لم تكن في وجود دليل، بل في كفايته واستقلاليته. تقييم الدليل هو ما يحوّل المهمة من جمع أوراق إلى استنتاج مدعوم.'},
]

s5 = [
 {'type':'ul','items':[
   'الدليل: ملاءمة + كفاية + موثوقية.',
   'ترتيب الموثوقية: خارجي مستقل > أصلي محمي > داخلي > شفهي.',
   'المقابلة تفسّر ولا تثبت.',
   'تحليل البيانات يكشف الأنماط لكنه يعتمد على جودة البيانات.',
   'الدليل يجب أن يسمح لشخص مختص بالوصول لنفس الاستنتاج.',
   'التعارض يُوثّق ويُحسم بمصدر أكثر استقلالية.']},
 {'type':'note','t':'أخطاء شائعة: قبول ملخص بدل مستند؛ بناء استنتاج عام على عينة صغيرة؛ تجاهل دليل معارض؛ وعدم توثيق مصدر الدليل وتاريخه.'},
]

s6 = [
 {'type':'p','t':'جودة الدليل تُقاس بثلاثة معايير: الملاءمة للهدف، والكفاية، والموثوقية. تُستخدم مصادر متعددة، ويُفضّل الأكثر استقلالية، ويُوثّق كل دليل بمصدره وتاريخه، ويُحسم التعارض بمصدر أقوى أو يُذكر صراحةً.'},
 {'type':'ul','items':[
   'الملاءمة قبل الكمية.',
   'الاستقلالية ترفع الموثوقية.',
   'الشهادة الشفهية تحتاج تأكيدًا.',
   'التوثيق يجعل النتيجة قابلة للتحقق.',
   'التعارض لا يُخفى.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['هل الدليل ملائم؟','هل يتعلق بالهدف المحدد والفترة؟'],
   ['هل الكمية كافية؟','حسب حجم المجتمع والمخاطرة'],
   ['هل المصدر موثوق؟','استقلالية + حماية + قابلية تأكيد'],
   ['ما أقوى دليل متاح؟','مصدر خارجي مستقل أو سجل أصلي محمي'],
   ['ماذا لو تعارض دليلان؟','وثّق التعارض واطلب مصدرًا أكثر استقلالية']]},
]

ar['mcq'] = [
 {'q':'أي خصائص الدليل تُقاس بالسؤال «هل يتعلق بالهدف المحدد؟»',
  'opts':['الكفاية','الملاءمة','الموثوقية','الحداثة'],
  'a':1,
  'why':'الملاءمة تعني ارتباط الدليل بالهدف والفترة. الكفاية كمّية، والموثوقية مصدرية.'},
 {'q':'أي دليل يُعد الأعلى موثوقية عادةً؟',
  'opts':['ملخص أعده موظف الإدارة',
          'تأكيد مباشر من مورد خارجي',
          'محضر مقابلة',
          'فاتورة داخلية'],
  'a':1,
  'why':'التأكيد من طرف خارجي مستقل أقوى من الدليل الداخلي أو الشهادة الشفهية أو الملخص غير الأصلي.'},
 {'q':'استنتاج عام مبني على ١٢ مطالبة من ٤٨٠. ما المشكلة الأساسية؟',
  'opts':['الملاءمة','الكفاية','الموثوقية','الحداثة'],
  'a':1,
  'why':'العينة غير كافية لدعم استنتاج عن المجتمع. المشكلة كفاية الدليل لا ملاءمته.'},
 {'q':'عند تعارض تقريرين داخليين، ما الإجراء الأنسب؟',
  'opts':['اختيار التقرير الأحدث',
          'فحص المصدر والفترة وطلب تأكيد من مصدر أكثر استقلالية',
          'تجاهل التعارض',
          'إبلاغ الجهة التنظيمية'],
  'a':1,
  'why':'التعارض يُحسم بمصدر أكثر استقلالية أو بتوضيح الفترة والنطاق، لا باختيار الأسهل ولا بالتجاهل.'},
 {'q':'ما الذي يجعل الدليل مقنعًا لشخص مختص؟',
  'opts':['أن يكون مطبوعًا',
          'أن يسمح له بالوصول لنفس الاستنتاج من الملف دون شرح شفهي',
          'أن يكون من الإدارة العليا',
          'أن يكون قصيرًا'],
  'a':1,
  'why':'المعيار هو قابلية التحقق: شخص مختص ومطلع يصل لنفس النتيجة من التوثيق. هذا ما يميز الملف الجيد.'},
 {'q':'ما أفضل استخدام للمقابلة في جمع الدليل؟',
  'opts':['إثبات التنفيذ',
          'فهم العملية والتفسيرات، مع تأكيد لاحق بمستندات',
          'استبدال فحص السجلات',
          'تحديد العقوبات'],
  'a':1,
  'why':'المقابلة تفهم وتفسر ولا تثبت التنفيذ، فتُستخدم مع تأكيد مستقل من مستندات أو سجلات.'},
 {'q':'ملخص من المالية يقول إن «جميع المطالبات معتمدة». ما تصنيفه؟',
  'opts':['دليل خارجي موثوق',
          'دليل داخلي غير أصلي يحتاج سجلات أصلية',
          'دليل كافٍ',
          'دليل مستقل'],
  'a':1,
  'why':'الملخص غير أصلي وغير مستقل، ولا يثبت الاعتماد. المطلوب تقرير نظام أو مستندات أصلية.'},
 {'q':'لماذا تُوثّق مصادر الأدلة وتواريخها؟',
  'opts':['لزيادة حجم الملف',
          'لتمكين التحقق وإعادة الأداء ولإثبات أن الدليل يعود للفترة المشمولة',
          'لأن الإدارة تطلب ذلك',
          'لتقليل الأسئلة'],
  'a':1,
  'why':'التوثيق يمكّن مراجعًا آخر من التحقق ويُثبت أن الدليل يخص الفترة الصحيحة، وهو شرط قبول الاستنتاج.'},
]

en = {}
en['title'] = 'Information sources and the quality of evidence'
en['sub'] = ('Part 2 · Section B — identifying suitable information sources (interviews, observation, walkthroughs, data '
             'analysis, documents) and evaluating evidence for relevance, sufficiency and reliability, and what makes '
             'evidence convincing to an informed professional (Standards 14.1 and 14.2).')

en['tree'] = [
 {'t': 'Information sources', 'kids': [
   'Interviews and surveys',
   'Direct observation',
   'Walkthroughs',
   'Documents and records',
   'Data and system analysis',
   'External sources and confirmations']},
 {'t': 'Qualities of good evidence', 'kids': [
   'Relevance to the objective',
   'Sufficiency (quantity)',
   'Reliability (source and credibility)',
   'Timeliness',
   'Verifiability']},
 {'t': 'Reliability ranking', 'kids': [
   'Evidence from an independent external source',
   'Original evidence from a protected system',
   'Unaudited internal evidence',
   'Oral statement']},
 {'t': 'Evaluation and documentation', 'kids': [
   'Evidence that lets an informed person reach the same conclusion',
   'Documenting source, date and purpose',
   'Linking evidence to the finding',
   'Retaining the file']},
]

en_s1 = [
 {'type':'p','t':'An engagement rests on evidence, not impression. Evidence is not whatever you find; it is information that is relevant to the objective, sufficient in quantity and reliable in source. Three qualities are tested together: reliable but irrelevant evidence is useless, relevant but insufficient evidence supports no conclusion, and sufficient evidence from a weak source convinces nobody.'},
 {'type':'p','t':'The reliability ranking recurs in the exam: evidence from an independent external source (bank statement, supplier confirmation) outranks internal evidence; original evidence from a protected system outranks a summary prepared by a person; and oral statements are the weakest because they depend on memory and interest.'},
 {'type':'note','t':'Rule: always ask who produced this evidence, whether they have an interest in the outcome, and whether it can be obtained from another source. Those three questions judge most evidence.'},
]

en_s2 = [
 {'type':'h','t':'1) Sources of information and their use'},
 {'type':'table','title':'Source, what it provides, its limits',
  'head':['Source','What it provides','Limits'],
  'rows':[
   ['Interview','Understanding and explanation','Memory and interest; needs corroboration'],
   ['Survey','The view of a wide group','Question wording and response bias'],
   ['Observation','Actual behaviour','Limited time and observer effect'],
   ['Walkthrough','Flow and risk points','One case'],
   ['Documents and records','Proof of performance','Alterable unless protected'],
   ['Data analysis','Population-wide patterns','Data quality and cleansing'],
   ['External sources','Independent confirmation','Timing, cost and access limits']]},
 {'type':'h','t':'2) Relevance, sufficiency and reliability'},
 {'type':'p','t':'Relevance: does the evidence address the specific objective? Price samples from one supplier do not prove competition works across all procurement. Sufficiency: is the quantity enough to support the conclusion? Three cases do not represent 400 transactions. Reliability: does the source have an interest, is the record protected from alteration, and can it be confirmed elsewhere?'},
 {'type':'table','title':'Reliability ranking in practice',
  'head':['Evidence','Reliability','Reason'],
  'rows':[
   ['Direct supplier confirmation','High','Independent of the organization'],
   ['Bank statement','High','External party'],
   ['Protected system log','High to medium','Depends on protection controls'],
   ['Internal invoice','Medium','Alterable and not independent'],
   ['Interview record','Medium','A statement needing corroboration'],
   ['Summary prepared by staff','Low','Neither original nor independent']]},
 {'type':'h','t':'3) What makes evidence convincing to an informed professional'},
 {'type':'p','t':'The Standard requires evidence that allows an informed, knowledgeable person to reach the same conclusion. The practical test: could another auditor take your file and reach the result without asking you? If it needs your oral explanation, documentation is incomplete. A good file states the source, the date, how the evidence was obtained and how it links to the finding.'},
 {'type':'h','t':'4) Reconciling conflicting evidence'},
 {'type':'ul','items':[
   'Do not ignore contrary evidence; document it and discuss it.',
   'Seek a more independent source to settle the conflict.',
   'Check whether one item is stale or covers a narrower scope.',
   'If the conflict remains significant, say so in the report rather than choosing the easier story.']},
]

en_s3 = [
 {'type':'p','t':'Questions give evidence and ask for its evaluation. The order: what is the objective, is the evidence relevant to it, who produced it, is a more independent source available, and is the quantity sufficient? A model answer adds a specific action: request external confirmation, widen the sample, or obtain the original record.'},
 {'type':'table','title':'Situation and appropriate action',
  'head':['Situation','Action'],
  'rows':[
   ['An employee provides a summary instead of the document','Request the original or a system copy'],
   ['An oral statement about a process','Request proof of performance (signature, log, email)'],
   ['Internal evidence only','Request external confirmation from an independent party'],
   ['A small sample used for a general conclusion','Widen the sample or analyse the population'],
   ['Two reports conflict','Examine period and source and identify the more independent one']]},
]

en_s4 = [
 {'type':'p','t':'A travel expense engagement: the team collected 12 claims, interviewed three employees, and obtained a summary from finance saying “all claims are approved”. No system log exists, and the policy sets a daily limit of SAR 800.'},
 {'type':'table','title':'Evidence and its quality',
  'head':['Evidence','Relevance','Reliability','What is needed'],
  'rows':[
   ['12 claims','Partial','Medium','A larger sample or the full population'],
   ['3 interviews','Explanatory','Low','Corroboration with documents'],
   ['Finance summary','General','Low','Original records or a system report'],
   ['The policy','High','High','The criterion for judgement']]},
 {'type':'calc','title':'Sample and population',
  'lines':[
   ['Travel claims in the period','480 claims'],
   ['Current sample','12 (2.5%)'],
   ['Proposed sample for a medium risk','60 claims (12.5%)'],
   ['Population value','SAR 1,440,000'],
   ['Current sample value','SAR 36,000'],
   ['Proposed sample value','SAR 180,000'],
   ['Decision','Widen the sample and request a system report for every claim above the limit']]},
 {'type':'note','t':'Notice the problem was not the absence of evidence but its sufficiency and independence. Evaluating evidence is what turns an engagement from collecting paper into a supported conclusion.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Evidence: relevance + sufficiency + reliability.',
   'Reliability: independent external > original protected > internal > oral.',
   'Interviews explain, they do not prove.',
   'Data analysis reveals patterns but depends on data quality.',
   'Evidence must let an informed person reach the same conclusion.',
   'Conflicts are documented and settled with a more independent source.']},
 {'type':'note','t':'Common mistakes: accepting a summary instead of a document; drawing a general conclusion from a small sample; ignoring contrary evidence; and failing to record the source and date.'},
]

en_s6 = [
 {'type':'p','t':'Evidence quality is measured by relevance to the objective, sufficiency and reliability. Multiple sources are used, the most independent is preferred, each item is documented with source and date, and conflicts are settled with a stronger source or disclosed.'},
 {'type':'ul','items':[
   'Relevance before quantity.',
   'Independence raises reliability.',
   'Oral statements need corroboration.',
   'Documentation makes the result verifiable.',
   'Conflicts are not hidden.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['Is the evidence relevant?','Does it address the specific objective and period?'],
   ['Is the quantity sufficient?','By population size and risk'],
   ['Is the source reliable?','Independence + protection + confirmability'],
   ['What is the strongest available evidence?','An independent external source or a protected original record'],
   ['What if two items conflict?','Document the conflict and seek a more independent source']]},
]

en['mcq'] = [
 {'q':'Which quality is measured by “does it address the specific objective?”',
  'opts':['Sufficiency','Relevance','Reliability','Timeliness'],
  'a':1,
  'why':'Relevance is the link to the objective and period. Sufficiency is quantity and reliability is about the source.'},
 {'q':'Which evidence is usually the most reliable?',
  'opts':['A summary prepared by management',
          'Direct confirmation from an external supplier',
          'An interview record',
          'An internal invoice'],
  'a':1,
  'why':'Confirmation from an independent external party is stronger than internal evidence, oral statements or non-original summaries.'},
 {'q':'A general conclusion drawn from 12 of 480 claims. What is the primary problem?',
  'opts':['Relevance','Sufficiency','Reliability','Timeliness'],
  'a':1,
  'why':'The sample is insufficient to support a conclusion about the population. The issue is quantity, not relevance.'},
 {'q':'When two internal reports conflict, what is the best action?',
  'opts':['Choose the more recent one',
          'Examine source and period and seek confirmation from a more independent source',
          'Ignore the conflict',
          'Notify the regulator'],
  'a':1,
  'why':'Conflicts are settled with a more independent source or by clarifying period and scope, not by choosing the easier story.'},
 {'q':'What makes evidence convincing to an informed professional?',
  'opts':['That it is printed',
          'That it lets them reach the same conclusion from the file without an oral explanation',
          'That it comes from senior management',
          'That it is short'],
  'a':1,
  'why':'The standard is verifiability: an informed person reaching the same result from the documentation. That defines a good file.'},
 {'q':'What is the best use of an interview in gathering evidence?',
  'opts':['Proving performance',
          'Understanding the process and explanations, with later documentary corroboration',
          'Replacing record inspection',
          'Determining penalties'],
  'a':1,
  'why':'Interviews explain and do not prove performance, so they are used with independent confirmation from documents or logs.'},
 {'q':'A finance summary states that “all claims are approved”. How is it classified?',
  'opts':['Reliable external evidence',
          'Internal non-original evidence needing original records',
          'Sufficient evidence',
          'Independent evidence'],
  'a':1,
  'why':'A summary is neither original nor independent and does not prove approval. A system report or original documents are required.'},
 {'q':'Why are evidence sources and dates documented?',
  'opts':['To enlarge the file',
          'To enable verification and reperformance and to prove the evidence belongs to the period',
          'Because management asks',
          'To reduce questions'],
  'a':1,
  'why':'Documentation lets another auditor verify and proves the evidence relates to the right period, which is a condition for accepting the conclusion.'},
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

d = {'slug':'c2-04','crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٤','crumb_en':'Part 2 · Section B · Topic 4',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-04.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
