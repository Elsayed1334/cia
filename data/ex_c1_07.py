# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-07.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٦) كيف تُبنى مصفوفة المخاطر عمليًا'},
 {'type':'p','t':'المصفوفة تربط كل هدف أو عملية بالمخاطر التي تهددها، ثم تقيس الاحتمال والأثر بمقياس موحد (١ إلى ٥ مثلًا). الخطأ الشائع أن تُبنى المصفوفة من قائمة مخاطر جاهزة، فتخرج عامة لا تخص المنشأة. الطريقة الصحيحة أن تبدأ من الأهداف: ما الذي يجب أن ينجح هذا العام؟ ثم تُسأل: ما الذي قد يمنعه؟'},
 {'type':'p','t':'جودة البيانات مسألة جوهرية: تقدير احتمال ٢٠٪ بلا أساس يحوّل المصفوفة إلى طقس إداري. حين لا تتوفر بيانات كافية، يُستخدم نطاق (١٥–٣٠٪) ويُذكر ذلك، ويُعاد التقدير عند توفر بيانات فعلية من الحوادث السابقة.'},
 {'type':'h','t':'٧) العلاقة بين إدارة المخاطر والرقابة الداخلية'},
 {'type':'p','t':'إدارة المخاطر تحدد ما يجب حمايته وكم يتحمل من الخطر، والرقابة الداخلية هي الوسيلة التي تخفض الخطر إلى المستوى المقبول. لذلك لا تُقيَّم الرقابة بمعزل عن المخاطر: ضابط قوي في منطقة منخفضة المخاطر إهدار للموارد، وضابط ضعيف في منطقة حرجة خطر جسيم. الاختبار الجيد يبدأ بالمخاطرة لا بالضابط.'},
 {'type':'h','t':'٨) مؤشرات الإنذار المبكر'},
 {'type':'table','title':'أمثلة على مؤشرات إنذار مبكر لكل نوع',
  'head':['النوع','مؤشر','عتبة تحذير'],
  'rows':[
   ['مالية','أعمار المدينين','تجاوز ٩٠ يومًا لأكثر من ١٥٪ من الرصيد'],
   ['تشغيلية','معدل أخطاء الإدخال','ارتفاع ٢٠٪ عن المتوسط ربع السنوي'],
   ['امتثال','ملاحظات الجهة التنظيمية','أي ملاحظة متكررة'],
   ['سمعة','شكاوى العملاء','زيادة ٣٠٪ في شهر'],
   ['تقنية','توقف الأنظمة','تجاوز ٤ ساعات في الحادث'],
   ['استراتيجية','تأخر المشاريع الرئيسية','تأخر أكثر من شهر عن الخطة']]},
 {'type':'p','t':'المؤشرات تحوّل إدارة المخاطر من رد فعل إلى استباق. المنشأة التي تكتشف ارتفاع أعمار المدينين قبل أن يتحول إلى أزمة سيولة تتصرف بمرونة أكبر، والمراجع الداخلي يستخدم هذه المؤشرات في تحديد توقيت المهام لا في نهايتها فقط.'},
]

en_add = [
 {'type':'h','t':'6) Building a risk matrix in practice'},
 {'type':'p','t':'The matrix links each objective or process to the risks that threaten it, then scores likelihood and impact on a common scale (1 to 5, for example). The common error is building it from a ready-made list, producing generic risks that do not belong to the organization. The right method starts from objectives: what must succeed this year? Then: what could prevent it?'},
 {'type':'p','t':'Data quality is central: a 20% likelihood with no basis turns the matrix into an administrative ritual. Where data is insufficient, use a range (15–30%), say so, and re-estimate once actual incident data is available.'},
 {'type':'h','t':'7) How risk management relates to internal control'},
 {'type':'p','t':'Risk management defines what must be protected and how much risk is acceptable; internal control is the means of reducing risk to that level. Controls are therefore never assessed in isolation: a strong control in a low-risk area wastes resources, and a weak control in a critical area is a serious exposure. Good testing starts from the risk, not the control.'},
 {'type':'h','t':'8) Early-warning indicators'},
 {'type':'table','title':'Early-warning indicators by risk type',
  'head':['Type','Indicator','Warning threshold'],
  'rows':[
   ['Financial','Receivable ageing','Over 90 days for more than 15% of the balance'],
   ['Operational','Input error rate','20% above the quarterly average'],
   ['Compliance','Regulator observations','Any repeated observation'],
   ['Reputational','Customer complaints','A 30% increase in a month'],
   ['Technology','System downtime','Any incident beyond four hours'],
   ['Strategic','Major project delay','More than a month behind plan']]},
 {'type':'p','t':'Indicators turn risk management from reaction into anticipation. An organization that sees receivables ageing before it becomes a liquidity crisis acts with more room, and the internal auditor uses the same indicators to time engagements rather than only review them afterwards.'},
]

ar_mcq = [
 {'q':'كيف تُبنى مصفوفة المخاطر بشكل صحيح؟',
  'opts':['من قائمة مخاطر جاهزة',
          'من أهداف المنشأة ثم المخاطر التي تهددها، بقياس موحد للاحتمال والأثر',
          'من تقارير المدقق الخارجي فقط',
          'من شكاوى الموظفين'],
  'a':1,
  'why':'المخاطر تُقاس بما يهدد الأهداف. البدء بقائمة جاهزة ينتج مخاطر عامة لا تعبّر عن المنشأة ولا تفيد في توجيه الموارد.'},
 {'q':'ما العلاقة الصحيحة بين إدارة المخاطر والرقابة الداخلية؟',
  'opts':['مفهومان متطابقان',
          'إدارة المخاطر تحدد الخطر المقبول، والرقابة تخفض الخطر إلى ذلك المستوى',
          'الرقابة تسبق تحديد المخاطر دائمًا',
          'إدارة المخاطر تخص المالية فقط'],
  'a':1,
  'why':'الرقابة وسيلة لتحقيق مستوى الخطر المقبول الذي تحدده إدارة المخاطر. لهذا تُقيَّم الرقابة دائمًا في ضوء المخاطرة لا بمعزل عنها.'},
]

en_mcq = [
 {'q':'How should a risk matrix be built?',
  'opts':['From a ready-made risk list',
          'From the organization’s objectives, then the risks that threaten them, scored on a common scale',
          'Only from the external auditor’s reports',
          'From employee complaints'],
  'a':1,
  'why':'Risk is measured against objectives. Starting from a ready list produces generic risks that neither describe the organization nor guide resources.'},
 {'q':'What is the correct relationship between risk management and internal control?',
  'opts':['They are the same concept',
          'Risk management sets the acceptable risk; controls reduce risk to that level',
          'Controls always come before identifying risk',
          'Risk management is a finance-only matter'],
  'a':1,
  'why':'Controls are the means of reaching the acceptable risk level set by risk management, which is why controls are always assessed in the light of the risk.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
