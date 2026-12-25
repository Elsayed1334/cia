# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-11.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٦) خطة التحقيق: العناصر السبعة'},
 {'type':'p','t':'التحقيق المنظم يحتاج خطة قصيرة مكتوبة: نطاق التحقيق (ما الواقعة وما حدودها الزمنية)، الفريق ومن يقوده، الجهة المخوّلة والقرار المطلوب، الأدلة المطلوب حفظها أولًا، الترتيب المتوقع للمقابلات، القيود القانونية (سرية، خصوصية، حقوق موظفين)، وموعد التقرير. الخطة تحمي التحقيق من التوسع العشوائي وتحمي المراجع من اتهام التحيز.'},
 {'type':'h','t':'٧) أخطاء المقابلة الشائعة'},
 {'type':'table','title':'الخطأ وأثره والبديل',
  'head':['الخطأ','أثره','البديل الصحيح'],
  'rows':[
   ['البدء بالاتهام','دفاعية وانغلاق','أسئلة مفتوحة عن العملية'],
   ['إظهار كل الأدلة','تعديل الرواية','إظهار ما يلزم فقط'],
   ['الاستنتاج بدل الوقائع','ضعف التوثيق','تسجيل الأقوال حرفيًا'],
   ['مقابلة الشاهد والموضوع معًا','تلوث الشهادة','مقابلات منفصلة'],
   ['التهديد بالعقوبة','بطلان الإفادة','الالتزام بالسياسة والقانون']]},
 {'type':'h','t':'٨) التعاون مع الأطراف الأخرى'},
 {'type':'p','t':'التحقيق الناجح تنسيقي: الإدارة القانونية تحدد ما يمكن مشاركته وما يجب حفظه، والموارد البشرية تتولى الجانب التأديبي، وتقنية المعلومات تحفظ الأدلة الرقمية بنسخ موثقة، والمدقق الخارجي قد يحتاج إبلاغًا إذا كان الغش جوهريًا في القوائم. المراجع الداخلي لا يعمل بمعزل، لكنه يحفظ دوره كمقدم تأكيد ومحلل لا كمنفّذ عقوبة.'},
 {'type':'p','t':'وفي كل الأحوال، التقرير النهائي يجب أن يفصل بين: الوقائع الثابتة، والاستنتاجات المهنية، والتوصيات. خلط الثلاثة يُضعف التقرير أمام أي مراجعة لاحقة، ويجعل الطعن في استنتاج واحد يطعن في التقرير كله.'},
]

en_add = [
 {'type':'h','t':'6) The investigation plan: seven elements'},
 {'type':'p','t':'A disciplined investigation needs a short written plan: the scope (which event, which period), the team and who leads it, the authorising party and the decision required, the evidence to be preserved first, the expected order of interviews, the legal constraints (confidentiality, privacy, employee rights), and the reporting date. The plan protects the investigation from random expansion and protects the auditor from accusations of bias.'},
 {'type':'h','t':'7) Common interview errors'},
 {'type':'table','title':'Error, effect and the correct alternative',
  'head':['Error','Effect','Correct alternative'],
  'rows':[
   ['Starting with an accusation','Defensiveness and closure','Open questions about the process'],
   ['Revealing all evidence','The account is reshaped','Show only what is necessary'],
   ['Recording conclusions rather than facts','Weak documentation','Record statements literally'],
   ['Interviewing witness and subject together','Contaminated testimony','Separate interviews'],
   ['Threatening penalties','The statement is invalidated','Follow policy and law']]},
 {'type':'h','t':'8) Working with the other parties'},
 {'type':'p','t':'A successful investigation is coordinated: legal decides what can be shared and what must be protected, HR handles the disciplinary side, IT preserves digital evidence with documented copies, and the external auditor may need notification where fraud is material to the statements. Internal audit does not work alone, but keeps its role as assurer and analyst, not as the executor of punishment.'},
 {'type':'p','t':'In every case the final report separates three things: established facts, professional conclusions and recommendations. Mixing them weakens the report in any later review and lets a challenge to one conclusion undermine the whole document.'},
]

ar_mcq = [
 {'q':'ما العنصر الذي يجب أن تتضمنه خطة التحقيق؟',
  'opts':['أسماء المشتبه بهم فقط',
          'النطاق والفريق والجهة المخوّلة والأدلة المطلوب حفظها وترتيب المقابلات والقيود القانونية',
          'تقدير العقوبة المتوقعة',
          'قائمة الشهود فقط'],
  'a':1,
  'why':'الخطة تحدد النطاق والمسؤوليات والترتيب والقيود. تقدير العقوبة ليس من عمل المراجع ولا يسبق إثبات الوقائع.'},
 {'q':'لماذا تُفصل المقابلات بين الشاهد والموضوع؟',
  'opts':['لتوفير الوقت',
          'لمنع تلوث الشهادة وتأثير أحدهما على الآخر',
          'لأن القانون يمنع الجمع',
          'لتسهيل الاعتراف'],
  'a':1,
  'why':'الفصل يمنع التنسيق والتلوث ويحفظ قيمة كل شهادة على حدة، وهو ممارسة معيارية في التحقيقات.'},
]

en_mcq = [
 {'q':'What must an investigation plan include?',
  'opts':['Only the names of suspects',
          'Scope, team, authorising party, evidence to preserve, interview order and legal constraints',
          'The expected penalty',
          'Only the witness list'],
  'a':1,
  'why':'The plan sets scope, responsibilities, sequence and constraints. Estimating penalties is not the auditor’s role and precedes proof.'},
 {'q':'Why are witness and subject interviews kept separate?',
  'opts':['To save time',
          'To prevent contamination and mutual influence',
          'Because the law forbids joint interviews',
          'To make confession easier'],
  'a':1,
  'why':'Separation prevents coordination and contamination and preserves the value of each statement, which is standard investigative practice.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
