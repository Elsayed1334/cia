# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-04.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٥) كيف تُكتب سياسة هدايا عملية'},
 {'type':'p','t':'السياسة الجيدة تحدد ثلاثة أشياء: حدًا قيميًا واضحًا (مثلًا ٢٠٠ ريال)، وإفصاحًا إلزاميًا عن أي هدية تتجاوز الحد أو ترتبط بجهة تحت المراجعة، وسجلًا مركزيًا يُراجع دوريًا. وتضيف قاعدة توقيت: لا تُقبل هدية من جهة يوجد بشأنها قرار أو مراجعة قائمة، مهما كانت قيمتها، لأن الخطر هنا في التوقع لا في القيمة.'},
 {'type':'p','t':'السياسة أيضًا تحمي المراجع: وجود حد مكتوب يعني أن الرفض ليس إساءة شخصية، وأن القبول المسموح موثق. غياب السياسة يضع المراجع في موقف تقديري في كل مرة، وهذا بذاته خطر على الموضوعية.'},
 {'type':'h','t':'٦) مصفوفة القرار الأخلاقي: أربعة أسئلة قبل التصرف'},
 {'type':'table','title':'الأسئلة الأربعة وتطبيقها',
  'head':['السؤال','ما يكشفه','مثال'],
  'rows':[
   ['هل أنا طرف في الموضوع؟','تضارب أو مراجعة ذاتية','راجعت ضابطًا صمّمته'],
   ['هل يوجد طرف قريب أو مصلحة؟','معارف شخصية أو مصلحة مالية','قريب يعمل في القسم'],
   ['هل الطلب يغيّر نتيجة؟','ضغط على النزاهة','طلب حذف ملاحظة'],
   ['هل الضرر محتمل لغيري؟','أثر على أطراف ثالثة','إفشاء معلومات مورد']]},
 {'type':'p','t':'إذا كانت الإجابة «نعم» على أي سؤال، فلا تبدأ العمل قبل معالجة: استبعاد، إعادة إسناد، إفصاح، أو رفض. وإذا كانت الإجابات كلها «لا»، فأنت في موقع يسمح بالحكم المهني العادي، ومع ذلك يبقى التوثيق ضروريًا لأن السؤال قد يُطرح لاحقًا.'},
 {'type':'h','t':'٧) النزاهة في التعامل مع النتائج غير المريحة'},
 {'type':'p','t':'أصعب اختبار للنزاهة ليس الهدية ولا التضارب، بل النتيجة التي تضر مسؤولًا قويًا. هنا يظهر الفرق بين مراجع يكتب «ملاحظة إدارية» بلغة مخففة، ومراجع يكتب النتيجة وأثرها ثم يترك القرار لمن يملكه. المعايير لا تطلب العداء، بل الدقة: وصف الواقعة، المعيار، الأثر، والتوصية.'},
 {'type':'p','t':'من الأدوات العملية: اكتب النتيجة بحيث تصمد لو قُرئت في اجتماع المجلس أمام الشخص المعني. إذا احتجت إلى تلطيف يغيّر المعنى، فالمشكلة في الصياغة أو في الضغط، وكلاهما يُعالج بالتوثيق والإبلاغ لا بالتخفيف.'},
]

en_add = [
 {'type':'h','t':'5) Writing a workable gifts policy'},
 {'type':'p','t':'A good policy sets three things: a clear value threshold (say SAR 200), mandatory disclosure of any gift above it or connected to a party under review, and a central log reviewed periodically. It adds a timing rule: no gift from a party with a live decision or audit, whatever its value, because the risk is the expectation rather than the amount.'},
 {'type':'p','t':'The policy also protects the auditor: a written threshold means refusing is not a personal insult, and permitted acceptance is documented. Without a policy the auditor is in a judgement call every time, which is itself an objectivity risk.'},
 {'type':'h','t':'6) The ethical decision matrix: four questions before acting'},
 {'type':'table','title':'The four questions and how they apply',
  'head':['Question','What it reveals','Example'],
  'rows':[
   ['Am I a party to the matter?','Conflict or self-review','I am assessing a control I designed'],
   ['Is there a close party or an interest?','Familiarity or financial interest','A relative works in the unit'],
   ['Does the request change a result?','Pressure on integrity','A request to delete a finding'],
   ['Could others be harmed?','Effect on third parties','Disclosing supplier information']]},
 {'type':'p','t':'If any answer is yes, do not start before treating it: exclusion, reassignment, disclosure or refusal. If all are no, ordinary professional judgement applies, and documentation is still required because the question may be asked later.'},
 {'type':'h','t':'7) Integrity with uncomfortable results'},
 {'type':'p','t':'The hardest integrity test is not a gift or a conflict but a result that harms a powerful person. That is where the difference shows between an auditor who writes a softened “management note” and one who states the finding and its effect and leaves the decision to whoever owns it. The Standards do not ask for hostility, but for precision: condition, criteria, effect and recommendation.'},
 {'type':'p','t':'A practical test: write the finding so it survives being read in a board meeting in front of the person concerned. If you need softening that changes the meaning, the problem is either the wording or the pressure, and both are handled by documentation and reporting, not by dilution.'},
]

ar_mcq = [
 {'q':'ما العنصر الذي يجب أن تتضمنه سياسة الهدايا لتحمي الموضوعية؟',
  'opts':['منع كل الهدايا بلا استثناء',
          'حد قيمي وإفصاح إلزامي وسجل مراجَع وقاعدة توقيت',
          'ترك التقدير للمراجع',
          'الاكتفاء بموافقة المدير المالي'],
  'a':1,
  'why':'السياسة الفعالة تحدد حدًا وإفصاحًا وسجلًا وقاعدة توقيت. المنع المطلق غير عملي، والتقدير الحر يعرّض الموضوعية للخطر.'},
 {'q':'مراجع يكتب نتيجة تخص مسؤولًا كبيرًا. ما معيار الصياغة الصحيح؟',
  'opts':['تلطيف الصياغة حتى لا تُغضب المسؤول',
          'وصف الواقعة والمعيار والأثر والتوصية بدقة تصمد أمام المجلس',
          'تأجيل النتيجة للعام القادم',
          'تحويلها إلى ملاحظة شفهية'],
  'a':1,
  'why':'النزاهة تعني الدقة لا العداء: وصف واضح للواقعة والمعيار والأثر والتوصية، بصياغة تصمد لو قُرئت أمام الشخص المعني.'},
]

en_mcq = [
 {'q':'What must a gifts policy include to protect objectivity?',
  'opts':['A ban on every gift',
          'A value threshold, mandatory disclosure, a reviewed log and a timing rule',
          'Leaving it to the auditor’s judgement',
          'Only the CFO’s approval'],
  'a':1,
  'why':'An effective policy sets a threshold, disclosure, a log and a timing rule. A total ban is impractical and free judgement exposes objectivity.'},
 {'q':'An auditor writes a finding about a senior manager. What is the correct standard for the wording?',
  'opts':['Soften it so the manager is not upset',
          'State the condition, criteria, effect and recommendation precisely enough to stand in front of the board',
          'Delay it to next year',
          'Make it an oral note'],
  'a':1,
  'why':'Integrity means precision, not hostility: a clear statement of condition, criteria, effect and recommendation that survives being read in front of the person concerned.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
