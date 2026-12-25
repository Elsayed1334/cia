# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-10.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٦) تقييم كفاية عملية إدارة مخاطر الغش: الأسئلة الخمسة'},
 {'type':'p','t':'التقييم يبدأ بخمسة أسئلة: هل يوجد تقييم لمخاطر الغش يغطي الأنماط والعمليات عالية التعرض؟ هل توجد ضوابط وقائية تُغلق الفرصة فعلًا؟ هل توجد ضوابط كاشفة تلتقط التجاوز؟ هل توجد استجابة منظمة وسريعة ومستقلة؟ وهل يرى المجلس المؤشرات والنتائج؟ أي «لا» هي فجوة، والفجوة تُوصف بأثرها لا بشعورنا تجاهها.'},
 {'type':'h','t':'٧) قناة الإبلاغ: ما يجعلها تعمل'},
 {'type':'p','t':'قناة الإبلاغ تفشل لأسباب متوقعة: تمر بإدارة قد تكون طرفًا، أو لا تحمي هوية المبلّغ، أو لا تُغلق بحد زمني، أو لا يعرف الموظفون بوجودها. القناة الفعالة: مستقلة عن الإدارة المعنية، متعددة الوسائط (هاتف/ويب/بريد)، سرية، بحد زمني للإغلاق وتصعيد آلي، وتقرير ربع سنوي للمجلس بعدد البلاغات وأنواعها ونتائجها.'},
 {'type':'p','t':'مؤشر جودة القناة ليس عدد البلاغات بل نسبة ما أدى إلى إجراء ونسبة ما أُغلق في الوقت المحدد. عدد كبير من البلاغات بلا إجراء يعني قناة تُفرّغ الثقة، وعدد قليل جدًا مع مخاطر معروفة يعني قناة لا يعرفها الناس أو لا يثقون بها.'},
 {'type':'h','t':'٨) جدوى الضوابط: كيف تُحسب'},
 {'type':'table','title':'مقارنة تكلفة الضابط بالخسارة المتوقعة',
  'head':['البند','المثال','القيمة'],
  'rows':[
   ['الخسارة المتوقعة بلا ضابط','احتمال ١٠٪ × ٢ مليون','٢٠٠٬٠٠٠ ريال'],
   ['تكلفة الضابط سنويًا','أتمتة + مراجعة','٦٠٬٠٠٠ ريال'],
   ['الخسارة المتوقعة بعد الضابط','احتمال ٣٪ × ٢ مليون','٦٠٬٠٠٠ ريال'],
   ['صافي المنفعة','٢٠٠٬٠٠٠ − ٦٠٬٠٠٠ − ٦٠٬٠٠٠','٨٠٬٠٠٠ ريال']]},
 {'type':'p','t':'هذه المقارنة تجعل التوصية قابلة للاعتماد. لكن انتبه: بعض الضوابط تُفرض لأسباب امتثال أو سمعة لا لحساب مالي مباشر، وحينها يُذكر السبب صراحةً ولا يُخفى تحت مبرر مالي ضعيف.'},
]

en_add = [
 {'type':'h','t':'6) Assessing the adequacy of fraud risk management: five questions'},
 {'type':'p','t':'The assessment starts with five questions: is there a fraud risk assessment covering schemes and high-exposure processes? Do preventive controls actually close the opportunity? Do detective controls catch overrides? Is there an organised, fast and independent response? And does the board see indicators and outcomes? Any “no” is a gap, and a gap is described by its effect, not by how we feel about it.'},
 {'type':'h','t':'7) The reporting channel: what makes it work'},
 {'type':'p','t':'Reporting channels fail for predictable reasons: they route through management that may be a party, they do not protect the reporter’s identity, they have no closure deadline, or employees do not know they exist. An effective channel is independent of the management concerned, multi-channel (phone, web, email), confidential, with a closure deadline and automatic escalation, and a quarterly board report on volume, types and outcomes.'},
 {'type':'p','t':'Quality is measured not by the number of reports but by the share leading to action and the share closed on time. Many reports with no action erode confidence; very few reports while risks are known means the channel is unknown or distrusted.'},
 {'type':'h','t':'8) Control cost-benefit: how to calculate it'},
 {'type':'table','title':'Control cost against expected loss',
  'head':['Item','Example','Value'],
  'rows':[
   ['Expected loss without the control','10% × SAR 2 million','SAR 200,000'],
   ['Annual control cost','Automation plus review','SAR 60,000'],
   ['Expected loss with the control','3% × SAR 2 million','SAR 60,000'],
   ['Net benefit','200,000 − 60,000 − 60,000','SAR 80,000']]},
 {'type':'p','t':'This comparison makes a recommendation approvable. But note: some controls are imposed for compliance or reputational reasons rather than a direct financial calculation, and then the reason is stated plainly rather than hidden behind a weak financial case.'},
]

ar_mcq = [
 {'q':'ما المؤشر الأفضل لجودة قناة الإبلاغ؟',
  'opts':['عدد البلاغات',
          'نسبة البلاغات التي أدت إلى إجراء ونسبة ما أُغلق في الوقت المحدد',
          'عدد قنوات التواصل',
          'عدد صفحات السياسة'],
  'a':1,
  'why':'العدد وحده لا يدل على الجودة. نسبة الإجراء ونسبة الإغلاق في الوقت المحدد تقيسان الفعالية الفعلية.'},
 {'q':'ضابط يخفض الخسارة المتوقعة من ٢٠٠ ألف إلى ٦٠ ألفًا وتكلفته ٦٠ ألفًا. ما الحكم الاقتصادي؟',
  'opts':['غير مجدٍ',
          'مجدٍ بصافي منفعة ٨٠ ألف ريال سنويًا',
          'مجدٍ فقط إذا كان آليًا',
          'لا يمكن الحكم'],
  'a':1,
  'why':'صافي المنفعة = ٢٠٠٬٠٠٠ − ٦٠٬٠٠٠ (خسارة متبقية) − ٦٠٬٠٠٠ (تكلفة) = ٨٠٬٠٠٠ ريال سنويًا.'},
]

en_mcq = [
 {'q':'Which is the best indicator of reporting channel quality?',
  'opts':['The number of reports',
          'The share of reports leading to action and the share closed on time',
          'The number of channels',
          'The number of pages in the policy'],
  'a':1,
  'why':'Volume alone says little about quality. The action rate and on-time closure rate measure actual effectiveness.'},
 {'q':'A control reduces expected loss from SAR 200,000 to SAR 60,000 and costs SAR 60,000. What is the economic judgement?',
  'opts':['Not justified',
          'Justified with a net benefit of SAR 80,000 a year',
          'Justified only if automated',
          'Cannot be judged'],
  'a':1,
  'why':'Net benefit = 200,000 − 60,000 (residual loss) − 60,000 (cost) = SAR 80,000 a year.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
