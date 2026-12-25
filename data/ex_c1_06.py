# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-06.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٥) كيف يقيس المراجع الحوكمة عمليًا'},
 {'type':'p','t':'تقييم الحوكمة ليس قراءة اللوائح، بل اختبار خمسة أسئلة: هل المجلس يعتمد الاستراتيجية والميثاق والخطة فعليًا أم يصادق شكليًا؟ هل الأعضاء المستقلون مستقلون فعلًا (بلا علاقات تجارية أو عائلية)؟ هل لجنة المراجعة تجتمع بما يكفي وتراجع ما يكفي؟ هل الإدارة تُبلَّغ بمخاطرها وتقرر بشأنها؟ وهل القرارات تُوثَّق وتُتابع؟ كل سؤال يقابله دليل مطلوب.'},
 {'type':'p','t':'مثال على التحويل إلى دليل: «المجلس يشرف على المخاطر» عبارة لا تُقاس. الدليل: محاضر اجتماعات تُظهر مناقشة سجل المخاطر، قرارات موثقة بتغيير الاستجابة، ومتابعة تنفيذها في الاجتماع التالي. غياب هذه الأدلة يعني إشرافًا اسميًا ولو كان عدد الاجتماعات كافيًا.'},
 {'type':'h','t':'٦) الثقافة: من الانطباع إلى المؤشر'},
 {'type':'p','t':'الثقافة تُقاس بمؤشرات مرتبطة بالسلوك: نسبة البلاغات التي أدت إلى إجراء، متوسط زمن الإغلاق، عدد الانتهاكات المكتشفة مقابل المبلغ عنها، دوران الموظفين في الإدارات عالية المخاطر، ونتائج استبيان السلوك. هذه المؤشرات يمكن مقارنتها بين الفروع وبين السنوات، فتظهر الأنماط بدلًا من الآراء.'},
 {'type':'p','t':'مؤشر مهم يُهمل: هل يبلغ الموظفون عن مخاوفهم؟ انخفاض البلاغات ليس دليل ثقافة جيدة؛ قد يكون دليل خوف. لذلك يقارن المراجع عدد البلاغات بحجم المنشأة وبعدد الانتهاكات المكتشفة بطرق أخرى، ويبحث عن تفسير للفجوة.'},
 {'type':'h','t':'٧) الامتثال: من يملك ماذا'},
 {'type':'table','title':'توزيع مسؤوليات الامتثال',
  'head':['النشاط','المالك','دور المراجعة الداخلية'],
  'rows':[
   ['تحديد المتطلبات النظامية','الامتثال/القانونية','تقييم شمول التحديد'],
   ['تشغيل ضوابط الامتثال','الإدارات التشغيلية','تقييم التصميم والفعالية'],
   ['التحقيق في المخالفات','الإدارة/القانونية','مساندة وتقييم العملية'],
   ['الإبلاغ للجهة التنظيمية','الإدارة العليا','تقييم الالتزام بالمواعيد'],
   ['تقرير للمجلس','الامتثال/المراجعة الداخلية','تأكيد مستقل عن كفاية الإطار']]},
 {'type':'p','t':'الخطأ المتكرر في الحوكمة أن تتحول المراجعة الداخلية إلى «أمانة سر» للجنة المراجعة: تُعدّ المحاضر وتتابع القرارات وتُنسّق مع المدقق الخارجي. هذا عمل إداري يستهلك وقت الوظيفة ويضعف استقلالها في نظر المجلس نفسه.'},
]

en_add = [
 {'type':'h','t':'5) How an auditor actually measures governance'},
 {'type':'p','t':'Assessing governance is not reading regulations; it is testing five questions: does the board genuinely approve strategy, charter and plan, or only ratify? Are independent members genuinely independent (no business or family ties)? Does the audit committee meet enough and review enough? Is management informed of its risks and does it decide on them? And are decisions documented and followed up? Each question needs evidence.'},
 {'type':'p','t':'An example of turning a statement into evidence: “the board oversees risk” cannot be measured. Evidence is minutes showing discussion of the risk register, documented decisions to change a response, and follow-up of implementation at the next meeting. Without such evidence, oversight is nominal however many meetings take place.'},
 {'type':'h','t':'6) Culture: from impression to indicator'},
 {'type':'p','t':'Culture is measured with behaviour-linked indicators: the share of reports leading to action, average closure time, breaches detected versus reported, staff turnover in high-risk units, and conduct survey results. These can be compared across branches and years, revealing patterns rather than opinions.'},
 {'type':'p','t':'One neglected indicator: do people report concerns? Fewer reports is not evidence of good culture; it may be evidence of fear. The auditor compares report volume with the organization’s size and with breaches found through other means, and looks for an explanation of the gap.'},
 {'type':'h','t':'7) Compliance: who owns what'},
 {'type':'table','title':'Allocation of compliance responsibilities',
  'head':['Activity','Owner','Internal audit role'],
  'rows':[
   ['Defining regulatory requirements','Compliance / legal','Assess completeness of the definition'],
   ['Operating compliance controls','Business units','Assess design and effectiveness'],
   ['Investigating breaches','Management / legal','Support and assess the process'],
   ['Reporting to the regulator','Senior management','Assess timeliness and adherence'],
   ['Board reporting','Compliance / internal audit','Independent assurance on framework adequacy']]},
 {'type':'p','t':'A recurring governance failure is turning internal audit into the audit committee’s secretariat: preparing minutes, tracking decisions and coordinating the external auditor. That is administrative work that consumes audit time and weakens the function’s standing in the board’s own eyes.'},
]

ar_mcq = [
 {'q':'كيف يُثبت المراجع أن المجلس يشرف فعليًا على المخاطر؟',
  'opts':['بعدد اجتماعات المجلس فقط',
          'بمحاضر تُظهر مناقشة سجل المخاطر وقرارات موثقة ومتابعة تنفيذها',
          'بوجود سياسة مخاطر معتمدة',
          'بعدد أعضاء المجلس'],
  'a':1,
  'why':'الإشراف الفعلي يظهر في المناقشة والقرار والمتابعة الموثقة. العدد والسياسة والهيكل مؤشرات شكلية لا تُثبت الإشراف.'},
 {'q':'انخفاض عدد بلاغات المخبرين في منشأة كبيرة. ما التفسير الأنسب؟',
  'opts':['ثقافة ممتازة بالضرورة',
          'قد يكون دليل خوف؛ يُقارن بحجم المنشأة والانتهاكات المكتشفة بطرق أخرى',
          'لا معنى للمؤشر',
          'دليل على كفاءة الامتثال'],
  'a':1,
  'why':'قلة البلاغات قد تعني ثقة أو خوفًا. المقارنة بالمكتشف بطرق أخرى وبحجم المنشأة هي ما يفسر المؤشر.'},
]

en_mcq = [
 {'q':'How does an auditor evidence that the board genuinely oversees risk?',
  'opts':['By the number of board meetings only',
          'By minutes showing risk register discussion, documented decisions and follow-up of implementation',
          'By the existence of an approved risk policy',
          'By the number of board members'],
  'a':1,
  'why':'Real oversight shows in documented discussion, decisions and follow-up. Meeting counts, policies and structure are formal indicators that do not evidence oversight.'},
 {'q':'A large organization has very few whistleblower reports. What is the best interpretation?',
  'opts':['Necessarily an excellent culture',
          'It may indicate fear; compare it with the organization’s size and breaches found through other means',
          'The indicator is meaningless',
          'Evidence of compliance efficiency'],
  'a':1,
  'why':'Few reports can mean confidence or fear. Comparing with breaches found otherwise and with size is what explains the indicator.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
