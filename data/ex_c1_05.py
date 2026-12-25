# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-05.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٥) كيف تُبنى مصفوفة الكفاءات'},
 {'type':'p','t':'المصفوفة تربط كل نوع مهمة بالمهارات المطلوبة وتقيّم الفريق عليها بثلاث درجات: متمكن، يحتاج مساندة، غير متاح. الناتج خطة تدريب واضحة بدلًا من «نحتاج تدريبًا». مثال: مهام أمن المعلومات تحتاج مهارات تقنية وتقييم ضوابط؛ إذا كانت درجة الفريق «يحتاج مساندة» في ثلاث مهام متتالية، فالقرار تدريب أو استقدام خبير لا تنفيذ بلا كفاءة.'},
 {'type':'p','t':'المصفوفة أداة إثبات أيضًا: إذا سأل المجلس لماذا استُقدم خبير بمبلغ معين، فالإجابة موجودة في الفجوة الموثقة. وإذا لم تكن الفجوة موثقة، يصبح الاستقدام تكلفة بلا مبرر والتأخير إهمالًا بلا تفسير.'},
 {'type':'h','t':'٦) الشك المهني: ثلاثة فروق دقيقة'},
 {'type':'table','title':'الشك المهني مقابل مفاهيم قريبة',
  'head':['المفهوم','ما يعنيه','ما لا يعنيه'],
  'rows':[
   ['الشك المهني','تقييم نقدي لموثوقية المعلومة','اتهام مسبق أو عداء'],
   ['العناية الواجبة','جهد متناسب مع الخطر والتكلفة','فحص كل معاملة'],
   ['الحياد','عدم الانحياز لطرف','عدم الاهتمام بالنتيجة']]},
 {'type':'p','t':'في التطبيق: الشك يدفعك لطلب المستند الأصلي، ومقارنة مصدرين، وفحص التفسير بمنطق. لكنه لا يدفعك إلى إعلان شكوكك للإدارة أو إلى تفتيش مكتب موظف. الشك المهني حالة ذهنية داخلية تظهر في الإجراءات، لا في الاتهامات.'},
 {'type':'h','t':'٧) السرية في الممارسة اليومية'},
 {'type':'p','t':'أكثر انتهاكات السرية لا تكون مقصودة: ملف يُرسل بالبريد بلا تشفير، مجلد مشترك لكل الفريق، نسخة احتياطية على جهاز شخصي، أو محادثة جانبية تكشف اسم مورد. المعالجة بسيطة لكنها تحتاج انضباطًا: صلاحيات بالحد الأدنى، تشفير الملفات الحساسة، مساحة عمل مشتركة واحدة، وحذف آمن عند انتهاء الحاجة.'},
 {'type':'p','t':'وفي حالة حدوث حادث تسريب، المسار الصحيح: احتواء فوري، توثيق، إبلاغ المستوى المخوّل والجهة المعنية وفق القانون، ثم إصلاح السبب. إخفاء الحادث يفاقم الأثر ويحوّل خطأ تقنيًا إلى مخالفة أخلاقية.'},
]

en_add = [
 {'type':'h','t':'5) Building a competency matrix'},
 {'type':'p','t':'The matrix links each engagement type to the skills it needs and rates the team on three levels: proficient, needs support, unavailable. The output is a clear development plan instead of “we need training”. For example, information security engagements need technical skills and control assessment; if the team rates “needs support” on three consecutive engagements, the decision is training or an expert, not delivery without competence.'},
 {'type':'p','t':'The matrix is also evidence: when the board asks why an expert was engaged at a certain cost, the documented gap answers. Without a documented gap, engagement becomes an unexplained cost and delay becomes unexplained neglect.'},
 {'type':'h','t':'6) Professional skepticism: three fine distinctions'},
 {'type':'table','title':'Skepticism versus nearby concepts',
  'head':['Concept','What it means','What it does not mean'],
  'rows':[
   ['Professional skepticism','A critical assessment of information reliability','Presuming guilt or hostility'],
   ['Due professional care','Effort proportionate to risk and cost','Testing every transaction'],
   ['Impartiality','Not favouring a party','Being indifferent to the outcome']]},
 {'type':'p','t':'In practice skepticism drives asking for the original document, comparing two sources and testing the explanation logically. It does not drive announcing suspicions to management or searching an employee’s desk. It is an internal state of mind that shows in procedures, not in accusations.'},
 {'type':'h','t':'7) Confidentiality in daily practice'},
 {'type':'p','t':'Most confidentiality breaches are not intentional: a file emailed unencrypted, a folder shared with the whole team, a backup on a personal device, or a side conversation that names a supplier. The fix is simple but needs discipline: least-privilege access, encryption for sensitive files, one shared workspace, and secure deletion when the need ends.'},
 {'type':'p','t':'When a leak happens, the right path is immediate containment, documentation, reporting to the authorized level and to the authority where required, then fixing the cause. Concealing the incident worsens the effect and turns a technical error into an ethical breach.'},
]

ar_mcq = [
 {'q':'فريق يحتاج مساندة في مهام أمن المعلومات لثلاث مهام متتالية. ما القرار المناسب؟',
  'opts':['الاستمرار لأن الخبرة تأتي بالممارسة',
          'تدريب أو استقدام خبير قبل المهام القادمة',
          'استبعاد أمن المعلومات من الخطة',
          'تقليل حجم العينة'],
  'a':1,
  'why':'الفجوة الموثقة تُغلق بتدريب أو خبير (3.1). الاستمرار بلا كفاءة يخالف المعيار، والاستبعاد يترك مخاطرة عالية بلا تغطية.'},
 {'q':'أي سلوك يعبّر عن الشك المهني الصحيح؟',
  'opts':['إعلان الشكوك للإدارة قبل التحقق',
          'طلب المستند الأصلي ومقارنة مصدرين قبل قبول التفسير',
          'قبول التفسير لتوفير الوقت',
          'تفتيش مكتب الموظف'],
  'a':1,
  'why':'الشك المهني يظهر في الإجراءات: مستند أصلي، مصدر ثانٍ، فحص منطقي. الإعلان والتفتيش ليسا من أدواته.'},
]

en_mcq = [
 {'q':'A team has needed support on information security engagements three times in a row. What is the right decision?',
  'opts':['Continue because experience comes with practice',
          'Train or engage an expert before the next engagements',
          'Remove information security from the plan',
          'Reduce the sample size'],
  'a':1,
  'why':'A documented gap is closed by training or an expert (3.1). Continuing without competence breaches the Standard, and removing it leaves a high risk uncovered.'},
 {'q':'Which behaviour reflects proper professional skepticism?',
  'opts':['Announcing suspicions to management before verifying',
          'Requesting the original document and comparing two sources before accepting an explanation',
          'Accepting the explanation to save time',
          'Searching an employee’s desk'],
  'a':1,
  'why':'Skepticism shows in procedures: originals, a second source, logical testing. Announcement and searches are not its tools.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
