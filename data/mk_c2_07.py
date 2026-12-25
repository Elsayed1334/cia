# -*- coding: utf-8 -*-
import json, os

ar = {}
ar['title'] = 'أوراق العمل والاستنتاجات والتوثيق'
ar['sub'] = ('الجزء الثاني · القسم ب — تنظيم أوراق العمل واكتمالها وكفاية الدليل فيها، الربط بينها وبين النتائج، '
             'عوامل الاحتفاظ والتوثيق والمتطلبات التنظيمية، وتجميع النتائج وصياغة استنتاج المهمة '
             '(المعايير 14.5 و14.6).')

ar['tree'] = [
 {'t': 'أوراق العمل', 'kids': [
   'دليل على العمل المنجز',
   'دعم للاستنتاج',
   'تنظيم واضح ومرجعية',
   'مراجعة إشرافية']},
 {'t': 'الاكتمال والكفاية', 'kids': [
   'الغرض والمصدر والتاريخ',
   'الإجراء المنفذ والنتيجة',
   'الدليل المرفق',
   'الخلاصة المهنية']},
 {'t': 'الربط بالنتائج', 'kids': [
   'كل نتيجة لها مرجع في أوراق العمل',
   'كل دليل مرتبط بمعيار',
   'لا نتيجة بلا دليل']},
 {'t': 'الاحتفاظ والتوثيق', 'kids': [
   'المتطلبات التنظيمية',
   'سياسات المنشأة',
   'مدة الاحتفاظ والسرية',
   'النسخ والحماية']},
 {'t': 'استنتاج المهمة', 'kids': [
   'تجميع النتائج وتقييم دلالتها',
   'فعالية الحوكمة والمخاطر والرقابة',
   'حدود الاستنتاج وقيوده',
   'صياغة متوازنة']},
]

s1 = [
 {'type':'p','t':'أوراق العمل ليست أرشيفًا، بل حجة موثقة. الغرض منها ثلاثة: إثبات أن العمل أُنجز كما خُطط، ودعم الاستنتاجات بأدلة قابلة للتحقق، وتمكين مراجع آخر من إعادة الأداء والوصول لنفس النتيجة. ورقة عمل لا تحقق الثالث لا قيمة لها.'},
 {'type':'p','t':'الاستنتاج ليس مجموع النتائج. مهمة فيها ١٢ نتيجة لا تنتهي بـ ١٢ سطرًا، بل بحكم على الموضوع: هل الحوكمة والمخاطر والرقابة في هذا النشاط فعّالة، كليًا أو جزئيًا، وما حدود هذا الحكم. وهذا الحكم هو ما يستخدمه المجلس والإدارة، لا قائمة الملاحظات.'},
 {'type':'note','t':'قاعدة: لا نتيجة بلا مرجع في أوراق العمل، ولا استنتاج بلا نتيجة تسنده، ولا تقرير بلا حدود واضحة للاستنتاج.'},
]

s2 = [
 {'type':'h','t':'١) تنظيم أوراق العمل'},
 {'type':'p','t':'التنظيم الجيد يبدأ بفهرس يربط المخاطر بالإجراءات بالنتائج. لكل ورقة: الغرض، المصدر، التاريخ، الإجراء المنفذ، النتيجة، الدليل المرفق، والخلاصة المهنية. والفهرس يجعل المراجعة الإشرافية سريعة ويجعل إعادة الأداء ممكنة بعد أشهر.'},
 {'type':'table','title':'محتويات ورقة العمل الجيدة',
  'head':['العنصر','مثال'],
  'rows':[
   ['الغرض','اختبار الاعتماد المزدوج فوق ٥٠ ألفًا'],
   ['المصدر','تقرير أوامر الشراء ١ يناير–٣٠ سبتمبر'],
   ['التاريخ','تاريخ السحب والتنفيذ'],
   ['الإجراء','تحليل ٢٤٠ أمرًا + فحص ٤٠ مستندًا'],
   ['النتيجة','٤ حالات بلا اعتماد ثانٍ'],
   ['الدليل','ملف التحليل + نسخ المستندات'],
   ['الخلاصة','انحراف جوهري يستدعي نتيجة']]},
 {'type':'h','t':'٢) اكتمال أوراق العمل وكفايتها'},
 {'type':'p','t':'الاكتمال يعني أن كل ما يلزم لفهم النتيجة موجود: الإجراء والدليل والحكم. والكفاية تعني أن الدليل يكفي لدعم النتيجة. ورقة تقول «تم اختبار الاعتماد» بلا عدد ولا عينة ولا مستندات ليست دليلًا، بل ادعاء.'},
 {'type':'h','t':'٣) الربط بين أوراق العمل والنتائج'},
 {'type':'ul','items':[
   'كل نتيجة في التقرير لها مرجع ورقة عمل محدد.',
   'كل رقم في التقرير يمكن تتبعه إلى مصدره.',
   'الاستنتاجات الجزئية موثقة قبل صياغة التقرير.',
   'الملاحظات التي لم تصل لنتيجة تُوثّق أيضًا مع سبب استبعادها.']},
 {'type':'h','t':'٤) الاحتفاظ والتوثيق'},
 {'type':'p','t':'الاحتفاظ يخضع لثلاثة اعتبارات: المتطلبات التنظيمية (بعض القطاعات تحدد مددًا)، وسياسة المنشأة، واحتياجات المتابعة والمساءلة. المدة الشائعة سبع سنوات، لكن القطاع المالي والصحي قد يطلب أكثر. والأهم: الحفظ الآمن والنسخ الاحتياطي والصلاحيات، لأن أوراق العمل تحتوي بيانات حساسة.'},
 {'type':'h','t':'٥) صياغة استنتاج المهمة'},
 {'type':'p','t':'الاستنتاج يجيب: هل النظام في هذا النشاط فعّال؟ وما مستوى الثقة؟ وما القيود؟ الصياغة المتوازنة تذكر ما يعمل وما لا يعمل، وتفصل بين «لا ملاحظات جوهرية» و«لم نختبر كل شيء». وإذا كانت المهمة استشارية، فالاستنتاج يصف القيمة المتحققة لا حكمًا على الفعالية.'},
 {'type':'table','title':'صياغة استنتاج ضعيف مقابل قوي',
  'head':['ضعيف','قوي'],
  'rows':[
   ['«الضوابط جيدة»','«ضوابط الاعتماد فعّالة في ٩٠٪ من الحالات المختبرة، مع فجوة في ضابط الاعتماد المزدوج»'],
   ['«لا ملاحظات»','«لم نلاحظ انحرافات جوهرية في العينة المختبرة (٤٠ من ٢٤٠ أمرًا)»'],
   ['«يوجد قصور»','«قصور في إدارة تغيير إعدادات النظام أدى إلى ١١٠٤ أوامر بلا اعتماد ثانٍ»']]},
]

s3 = [
 {'type':'p','t':'في الأسئلة، يُطلب تقييم أوراق عمل أو استنتاج. ابحث عن: هل يوجد مرجع يربط النتيجة بالدليل؟ هل الورقة تذكر المصدر والتاريخ؟ هل الاستنتاج يذكر حدوده؟ الجواب النموذجي يضيف ما ينقص لا ما هو موجود.'},
 {'type':'table','title':'النقص والتصحيح',
  'head':['النقص','التصحيح'],
  'rows':[
   ['نتيجة بلا مرجع','إضافة مرجع ورقة العمل والدليل'],
   ['ورقة بلا تاريخ','تسجيل تاريخ السحب والتنفيذ'],
   ['استنتاج مطلق بلا حدود','إضافة نطاق الاختبار والعينة'],
   ['دليل محفوظ بلا صلاحيات','تقييد الوصول والنسخ الاحتياطي'],
   ['ملاحظات مستبعدة بلا سبب','توثيق سبب الاستبعاد']]},
]

s4 = [
 {'type':'p','t':'مهمة دورة الشراء: ٢٤٠ أمرًا، عينة ٤٠، ٤ حالات بلا اعتماد ثانٍ، ملف أوراق عمل من ٣٢ ورقة. المراجعة الإشرافية وجدت أن ٦ أوراق بلا تاريخ، ونتيجتين بلا مرجع، واستنتاجًا يقول «الضوابط فعّالة» رغم وجود الانحراف.'},
 {'type':'table','title':'المشكلة والإصلاح',
  'head':['المشكلة','الأثر','الإصلاح'],
  'rows':[
   ['٦ أوراق بلا تاريخ','لا يمكن إثبات الفترة','تسجيل التواريخ'],
   ['نتيجتان بلا مرجع','لا يمكن التحقق','ربط الأوراق بالنتائج'],
   ['استنتاج «فعّالة» مع انحراف','تضليل القارئ','صياغة متوازنة تذكر الفجوة'],
   ['لا ذكر لحدود العينة','قراءة خاطئة للتغطية','إضافة نطاق الاختبار']]},
 {'type':'calc','title':'جهد المراجعة الإشرافية',
  'lines':[
   ['عدد أوراق العمل','٣٢'],
   ['أوراق تحتاج تصحيحًا','٦'],
   ['نسبة الأوراق الناقصة','١٨٫٧٪'],
   ['وقت التصحيح التقديري','٤ ساعات'],
   ['وقت إعادة العمل لو اكتُشفت بعد الإصدار','١٦ ساعة'],
   ['القرار','مراجعة إشرافية إلزامية قبل الإصدار']]},
 {'type':'note','t':'الأرقام تجعل المشكلة قابلة للتصرف: التصحيح قبل الإصدار يكلّف ربع تكلفة التصحيح بعده.'},
]

s5 = [
 {'type':'ul','items':[
   'أوراق العمل حجة موثقة لا أرشيف.',
   'كل ورقة: غرض، مصدر، تاريخ، إجراء، نتيجة، دليل، خلاصة.',
   'كل نتيجة في التقرير لها مرجع.',
   'الاحتفاظ يخضع للنظام والسياسة والاحتياج.',
   'الاستنتاج حكم على الفعالية بحدوده، لا مجموع ملاحظات.',
   'الصياغة المتوازنة تذكر ما يعمل وما لا يعمل.']},
 {'type':'note','t':'أخطاء شائعة: استنتاج مطلق من عينة صغيرة؛ نتيجة بلا مرجع؛ إهمال التواريخ؛ وحفظ أوراق العمل بلا ضوابط وصول.'},
]

s6 = [
 {'type':'p','t':'أوراق العمل تدعم الاستنتاج وتُمكّن التحقق، وتُبنى بفهرس يربط المخاطر بالإجراءات بالنتائج. والاستنتاج حكم متوازن على فعالية الحوكمة والمخاطر والرقابة في النشاط، بحدود واضحة ومراجع كاملة.'},
 {'type':'ul','items':[
   'التوثيق شرط التحقق.',
   'المرجع يربط النتيجة بالدليل.',
   'الاستنتاج يذكر حدوده.',
   'الحفظ آمن ومحدد المدة.',
   'المراجعة الإشرافية تسبق الإصدار.']},
]

s7 = [
 {'type':'table','title':'قواعد القرار',
  'head':['السؤال','القاعدة'],
  'rows':[
   ['ما الذي يجب أن تحتويه ورقة العمل؟','غرض، مصدر، تاريخ، إجراء، نتيجة، دليل، خلاصة'],
   ['كيف تُربط النتيجة بالدليل؟','مرجع ورقة عمل محدد لكل نتيجة'],
   ['كيف يُصاغ الاستنتاج؟','حكم على الفعالية بحدوده وبما يعمل وما لا يعمل'],
   ['ما مدة الاحتفاظ؟','حسب النظام والسياسة، وعادة ٧ سنوات'],
   ['من يراجع قبل الإصدار؟','المشرف، مع توثيق المراجعة']]},
]

ar['mcq'] = [
 {'q':'ما الغرض الأساسي من أوراق العمل؟',
  'opts':['حفظ الوقت',
          'إثبات العمل ودعم الاستنتاج وتمكين التحقق وإعادة الأداء',
          'إرضاء المدقق الخارجي',
          'تسجيل ساعات الفريق'],
  'a':1,
  'why':'أوراق العمل حجة موثقة تثبت الإجراء وتدعم النتيجة وتسمح لمراجع آخر بالوصول لنفس الاستنتاج.'},
 {'q':'ورقة عمل تقول «تم اختبار الاعتماد» بلا عدد ولا مستندات. ما تقييمها؟',
  'opts':['مقبولة إذا كان المراجع خبيرًا',
          'غير كافية: لا دليل ولا إجراء محدد',
          'مقبولة إذا وافق المشرف',
          'مقبولة إذا كان الوقت ضيقًا'],
  'a':1,
  'why':'الورقة تحتاج إجراءً محددًا ودليلًا قابلًا للتحقق. الخبرة والموافقة لا تعوّضان غياب الدليل.'},
 {'q':'استنتاج «الضوابط فعّالة» مع وجود انحراف جوهري في الاختبار. ما المشكلة؟',
  'opts':['لا مشكلة',
          'استنتاج مضلل لا يعكس الدليل، ويجب أن يكون متوازنًا',
          'المشكلة في العينة فقط',
          'المشكلة في التقرير لا في الاستنتاج'],
  'a':1,
  'why':'الاستنتاج يجب أن يعكس الدليل: ذكر ما يعمل وما لا يعمل. الاستنتاج المطلق مع وجود انحراف يضلل القارئ.'},
 {'q':'أي عنصر يجب أن تحتويه كل ورقة عمل؟',
  'opts':['اسم المدير المالي',
          'المصدر والتاريخ والإجراء والنتيجة والدليل',
          'تقدير التكلفة',
          'رأي الإدارة'],
  'a':1,
  'why':'هذه العناصر تمكّن التحقق وإعادة الأداء وتُثبت أن الدليل يعود للفترة المشمولة.'},
 {'q':'كيف تُصاغ حدود الاستنتاج؟',
  'opts':['بذكر نطاق الاختبار والعينة والقيود',
          'بعدم ذكر أي قيود',
          'بذكر أن النتيجة نهائية',
          'بتركها لتقدير القارئ'],
  'a':0,
  'why':'ذكر النطاق والعينة والقيود يمنع قراءة خاطئة للتغطية، وهو جزء من الصياغة المهنية المتوازنة.'},
 {'q':'ما أهمية مرجع ورقة العمل لكل نتيجة؟',
  'opts':['لتقليل عدد الصفحات',
          'لتمكين التحقق وربط النتيجة بالدليل',
          'لأن النظام يطلب ذلك',
          'لتسهيل الطباعة'],
  'a':1,
  'why':'المرجع يربط النتيجة بدليلها، فيصبح التقرير قابلًا للتحقق والمساءلة، ويستطيع مراجع آخر إعادة الأداء.'},
 {'q':'ما الاعتبارات التي تحكم مدة الاحتفاظ بأوراق العمل؟',
  'opts':['رغبة الفريق',
          'المتطلبات التنظيمية وسياسة المنشأة واحتياجات المتابعة',
          'حجم الملف',
          'عدد الصفحات'],
  'a':1,
  'why':'الاحتفاظ يخضع للنظام والسياسة واحتياجات المتابعة والمساءلة، مع حفظ آمن ونسخ احتياطي.'},
 {'q':'لماذا تُوثّق الملاحظات التي لم تصل إلى نتيجة؟',
  'opts':['لإطالة التقرير',
          'لإثبات أنها دُرست وسبب استبعادها',
          'لأنها قد تصبح نتيجة لاحقًا فقط',
          'لتقليل الأسئلة'],
  'a':1,
  'why':'توثيق الملاحظات المستبعدة يثبت أن العمل كان شاملًا وأن الاستبعاد كان قرارًا مهنيًا مسببًا لا إغفالًا.'},
]

en = {}
en['title'] = 'Workpapers, conclusions and documentation'
en['sub'] = ('Part 2 · Section B — organising workpapers, their completeness and the sufficiency of evidence in them, '
             'linking them to findings, retention and documentation requirements, and aggregating findings into the '
             'engagement conclusion (Standards 14.5 and 14.6).')

en['tree'] = [
 {'t': 'Workpapers', 'kids': [
   'Evidence that the work was performed',
   'Support for the conclusion',
   'Clear organisation and cross-references',
   'Supervisory review']},
 {'t': 'Completeness and sufficiency', 'kids': [
   'Purpose, source and date',
   'Procedure performed and result',
   'Attached evidence',
   'Professional conclusion']},
 {'t': 'Linking to findings', 'kids': [
   'Every finding has a workpaper reference',
   'Every item of evidence links to a criterion',
   'No finding without evidence']},
 {'t': 'Retention and documentation', 'kids': [
   'Regulatory requirements',
   'Organizational policy',
   'Retention period and confidentiality',
   'Copies and protection']},
 {'t': 'The engagement conclusion', 'kids': [
   'Aggregating findings and judging their significance',
   'Effectiveness of governance, risk and control',
   'The conclusion’s limits',
   'Balanced wording']},
]

en_s1 = [
 {'type':'p','t':'Workpapers are not an archive; they are a documented argument. They serve three purposes: proving the work was performed as planned, supporting conclusions with verifiable evidence, and enabling another auditor to reperform and reach the same result. A workpaper that fails the third has no value.'},
 {'type':'p','t':'The conclusion is not the sum of findings. An engagement with twelve findings does not end with twelve lines but with a judgement on the matter: is governance, risk management and control in this activity effective, wholly or partly, and what are the limits of that judgement? That judgement is what the board and management use, not the list of observations.'},
 {'type':'note','t':'Rule: no finding without a workpaper reference, no conclusion without a finding to support it, and no report without clear limits on the conclusion.'},
]

en_s2 = [
 {'type':'h','t':'1) Organising workpapers'},
 {'type':'p','t':'Good organisation starts with an index linking risks to procedures to findings. Each paper carries: purpose, source, date, procedure performed, result, attached evidence and professional conclusion. The index makes supervisory review fast and reperformance possible months later.'},
 {'type':'table','title':'What a good workpaper contains',
  'head':['Element','Example'],
  'rows':[
   ['Purpose','Testing dual approval above SAR 50,000'],
   ['Source','Purchase order report 1 January – 30 September'],
   ['Date','Extraction and execution date'],
   ['Procedure','Analysis of 240 orders plus inspection of 40 documents'],
   ['Result','4 cases without a second approval'],
   ['Evidence','Analysis file plus document copies'],
   ['Conclusion','A material exception requiring a finding']]},
 {'type':'h','t':'2) Completeness and sufficiency'},
 {'type':'p','t':'Completeness means everything needed to understand the finding is present: procedure, evidence and judgement. Sufficiency means the evidence supports the finding. A paper saying “approval was tested” with no count, sample or documents is not evidence; it is an assertion.'},
 {'type':'h','t':'3) Linking workpapers to findings'},
 {'type':'ul','items':[
   'Every finding in the report has a specific workpaper reference.',
   'Every figure in the report can be traced to its source.',
   'Partial conclusions are documented before the report is drafted.',
   'Observations that did not become findings are documented with the reason for exclusion.']},
 {'type':'h','t':'4) Retention and documentation'},
 {'type':'p','t':'Retention follows three considerations: regulatory requirements (some sectors set periods), organizational policy, and the needs of follow-up and accountability. Seven years is common, though financial and health sectors may require longer. More importantly: secure storage, backup and access controls, because workpapers contain sensitive data.'},
 {'type':'h','t':'5) Writing the engagement conclusion'},
 {'type':'p','t':'The conclusion answers: is the system in this activity effective, what is the level of confidence, and what are the limits? Balanced wording states what works and what does not, and separates “no significant findings” from “we did not test everything”. For an advisory engagement, the conclusion describes the value delivered rather than a judgement on effectiveness.'},
 {'type':'table','title':'Weak versus strong conclusion wording',
  'head':['Weak','Strong'],
  'rows':[
   ['“Controls are good”','“Approval controls were effective in 90% of cases tested, with a gap in dual approval”'],
   ['“No findings”','“No significant exceptions were noted in the sample tested (40 of 240 orders)”'],
   ['“There are deficiencies”','“A change management deficiency led to 1,104 orders without a second approval”']]},
]

en_s3 = [
 {'type':'p','t':'Questions ask you to assess workpapers or a conclusion. Look for: is there a reference linking the finding to evidence, does the paper record source and date, does the conclusion state its limits? The model answer adds what is missing, not what is present.'},
 {'type':'table','title':'Deficiency and correction',
  'head':['Deficiency','Correction'],
  'rows':[
   ['A finding with no reference','Add the workpaper reference and evidence'],
   ['A paper with no date','Record extraction and execution dates'],
   ['An absolute conclusion with no limits','Add the testing scope and sample'],
   ['Evidence stored without access controls','Restrict access and back up'],
   ['Excluded observations with no reason','Document the reason for exclusion']]},
]

en_s4 = [
 {'type':'p','t':'A procure-to-pay engagement: 240 orders, a sample of 40, four cases without a second approval, and a 32-paper workpaper file. Supervisory review found six papers with no date, two findings with no reference, and a conclusion reading “controls are effective” despite the exception.'},
 {'type':'table','title':'Problem, effect, fix',
  'head':['Problem','Effect','Fix'],
  'rows':[
   ['Six papers with no date','The period cannot be evidenced','Record the dates'],
   ['Two findings with no reference','Verification is impossible','Link papers to findings'],
   ['“Effective” despite an exception','Misleading to the reader','Balanced wording stating the gap'],
   ['No statement of sample limits','Wrong reading of coverage','State the testing scope']]},
 {'type':'calc','title':'The cost of supervisory review',
  'lines':[
   ['Workpapers','32'],
   ['Papers needing correction','6'],
   ['Share of incomplete papers','18.7%'],
   ['Estimated correction time','4 hours'],
   ['Rework time if found after issue','16 hours'],
   ['Decision','Mandatory supervisory review before issue']]},
 {'type':'note','t':'The numbers make the problem actionable: correcting before issue costs a quarter of correcting after.'},
]

en_s5 = [
 {'type':'ul','items':[
   'Workpapers are a documented argument, not an archive.',
   'Each paper: purpose, source, date, procedure, result, evidence, conclusion.',
   'Every finding in the report has a reference.',
   'Retention follows regulation, policy and need.',
   'The conclusion judges effectiveness within limits, not a list of observations.',
   'Balanced wording states what works and what does not.']},
 {'type':'note','t':'Common mistakes: an absolute conclusion from a small sample; a finding without a reference; missing dates; and storing workpapers without access controls.'},
]

en_s6 = [
 {'type':'p','t':'Workpapers support the conclusion and enable verification, built on an index linking risks to procedures to findings. The conclusion is a balanced judgement on the effectiveness of governance, risk management and control in the activity, with clear limits and complete references.'},
 {'type':'ul','items':[
   'Documentation is a condition of verification.',
   'A reference links the finding to evidence.',
   'The conclusion states its limits.',
   'Retention is secure and time-bound.',
   'Supervisory review precedes issue.']},
]

en_s7 = [
 {'type':'table','title':'Decision rules',
  'head':['Question','Rule'],
  'rows':[
   ['What must a workpaper contain?','Purpose, source, date, procedure, result, evidence, conclusion'],
   ['How is a finding linked to evidence?','A specific workpaper reference for each finding'],
   ['How is the conclusion written?','A judgement on effectiveness within limits, stating what works and what does not'],
   ['What is the retention period?','By regulation and policy, commonly seven years'],
   ['Who reviews before issue?','The supervisor, with the review documented']]},
]

en['mcq'] = [
 {'q':'What is the primary purpose of workpapers?',
  'opts':['Saving time',
          'Evidencing the work, supporting the conclusion and enabling verification and reperformance',
          'Satisfying the external auditor',
          'Recording team hours'],
  'a':1,
  'why':'Workpapers are a documented argument that proves the procedure, supports the finding and lets another auditor reach the same conclusion.'},
 {'q':'A workpaper says “approval was tested” with no count and no documents. How is it assessed?',
  'opts':['Acceptable if the auditor is experienced',
          'Insufficient: no evidence and no defined procedure',
          'Acceptable if the supervisor agrees',
          'Acceptable if time was short'],
  'a':1,
  'why':'The paper needs a defined procedure and verifiable evidence. Experience and approval do not replace evidence.'},
 {'q':'A conclusion of “controls are effective” despite a material exception. What is the problem?',
  'opts':['None',
          'A misleading conclusion that does not reflect the evidence and must be balanced',
          'Only the sample is the problem',
          'Only the report is the problem'],
  'a':1,
  'why':'The conclusion must reflect the evidence: state what works and what does not. An absolute conclusion alongside an exception misleads the reader.'},
 {'q':'Which element must every workpaper contain?',
  'opts':['The CFO’s name',
          'Source, date, procedure, result and evidence',
          'A cost estimate',
          'Management’s opinion'],
  'a':1,
  'why':'These elements enable verification and reperformance and prove the evidence belongs to the period covered.'},
 {'q':'How are the limits of a conclusion expressed?',
  'opts':['By stating the testing scope, sample and limitations',
          'By omitting any limitation',
          'By declaring the result final',
          'By leaving it to the reader'],
  'a':0,
  'why':'Stating scope, sample and limitations prevents a misreading of coverage and is part of balanced professional wording.'},
 {'q':'Why does each finding need a workpaper reference?',
  'opts':['To reduce pages',
          'To enable verification and link the finding to evidence',
          'Because the system requires it',
          'To simplify printing'],
  'a':1,
  'why':'The reference links the finding to its evidence, making the report verifiable and accountable and allowing reperformance.'},
 {'q':'What governs the retention period for workpapers?',
  'opts':['The team’s preference',
          'Regulatory requirements, organizational policy and follow-up needs',
          'File size',
          'Page count'],
  'a':1,
  'why':'Retention follows regulation, policy and the needs of follow-up and accountability, with secure storage and backup.'},
 {'q':'Why are observations that did not become findings documented?',
  'opts':['To lengthen the report',
          'To show they were considered and why they were excluded',
          'Only because they might become findings later',
          'To reduce questions'],
  'a':1,
  'why':'Documenting excluded observations proves the work was comprehensive and that exclusion was a reasoned professional decision rather than an omission.'},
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

d = {'slug':'c2-07','crumb_ar':'الجزء الثاني · القسم ب · الموضوع ٧','crumb_en':'Part 2 · Section B · Topic 7',
     'chips':[['الفكرة ببساطة','The idea'],['التفاصيل','Detail'],['التطبيق المهني','Application'],
              ['حالة عملية','Practice case'],['حفظ وأخطاء','Memory'],['ملخص','Summary'],
              ['القواعد','Rules'],['أسئلة','Questions']],
     'sections':sections,'ar':ar,'en':en}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c2-07.json')
json.dump(d, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out))
