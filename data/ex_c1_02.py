# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-02.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٦) صياغة الاستنتاج: الفرق العملي بين المحدود والمعقول'},
 {'type':'p','t':'الفرق بين نوعي التأكيد يظهر أولًا في الصياغة. في التأكيد المعقول يقول المراجع: «ضوابط الصرف مصممة وتعمل بفعالية في الفترة من يناير إلى سبتمبر». في التأكيد المحدود يقول: «لم يصل إلى علمنا ما يخالف متطلبات السياسة». الأولى إثبات إيجابي يحتاج دليلًا أوسع، والثانية نفي يحتاج إجراءات أقل، لكنها لا تُفهم أبدًا كإثبات أن الضوابط سليمة.'},
 {'type':'p','t':'هذه الدقة ليست شكلية: إذا قرأ المجلس «لم نلاحظ ما يخالف» على أنها شهادة سلامة، فقد اتخذ قرارًا على أساس أعلى من التأكيد الممنوح. لذلك يوضح المراجع دائمًا طبيعة التأكيد وحدوده، خصوصًا حين يكون الموضوع عالي المخاطر أو حين يُطلب منه رأي سريع قبل قرار كبير.'},
 {'type':'p','t':'من الناحية العملية، اختيار الدرجة يعتمد على: أهمية الموضوع، وحساسية القرار الذي سيُبنى على النتيجة، وجودة نظام الرقابة (نظام قوي يسمح بتأكيد معقول بإجراءات أقل)، والوقت والموارد. القاعدة: كلما زاد أثر القرار، زادت الحاجة إلى تأكيد معقول ودليل أوسع.'},
 {'type':'h','t':'٧) من يحدد نوع الخدمة ومتى تُرفض'},
 {'type':'p','t':'نوع الخدمة ليس اختيارًا حرًا للمراجع: الميثاق يحدد الخدمات المسموح بها (المعيار 6.2)، والخطة السنوية تحدد ما هو مخصص من الوقت للتأكيد وما هو متاح للاستشارات. إذا طُلب عمل خارج الميثاق، فالقرار ليس «نعم أو لا» من المراجع وحده، بل تعديل الميثاق واعتماده من المجلس أولًا.'},
 {'type':'p','t':'الرفض يصبح واجبًا في ثلاث حالات: أن يخلق العمل مراجعة ذاتية لا يمكن معالجتها بضمانة، أو أن يضع الوظيفة في موقع مناصرة قرار إداري أمام المجلس، أو أن يستهلك موارد الخطة بما يهدد تغطية المخاطر العالية بلا قرار من المجلس. في الحالات الثلاث يكون الرفض مصحوبًا ببديل يخدم الطلب الأصلي.'},
 {'type':'h','t':'٨) تصنيف سريع: عشرة طلبات شائعة'},
 {'type':'table','title':'الطلب، التصنيف، والقرار',
  'head':['الطلب','التصنيف','القرار'],
  'rows':[
   ['تقييم فعالية ضوابط المشتريات','تأكيد','قبول ضمن الخطة'],
   ['تدريب رؤساء الأقسام على ضوابط الصرف','استشارة','قبول بضمانات وتوثيق'],
   ['إبداء رأي في تصميم ضوابط نظام جديد','استشارة','قبول قبل التنفيذ، وعدم الشهادة لاحقًا'],
   ['إدارة مشروع تطبيق نظام','عمل تنفيذي','رفض مع بديل'],
   ['تقييم التزام مورد بمستوى الخدمة','تأكيد','قبول'],
   ['مقارنة ممارسات المنشأة بممارسات السوق','استشارة','قبول بنطاق محدد'],
   ['التحقيق في مخالفة موظف','عمل إداري/قانوني','مساندة لا قيادة'],
   ['تقييم مخاطر طرف مستهدف للاستحواذ','استشارة (عناية واجبة)','قبول دون قرار استثماري'],
   ['إعداد تقرير امتثال دوري للجهة التنظيمية','عمل خط أول/ثانٍ','رفض أو نقل مع بديل'],
   ['مراجعة أمن معلومات تطبيق جديد','تأكيد','قبول ضمن الخطة']]},
 {'type':'p','t':'هذا الجدول هو أسرع طريقة للحكم في أسئلة التصنيف: ابحث عن كلمة «تقييم مقابل معايير» فهي تأكيد، أو «مساعدة بلا رأي» فهي استشارة، أو «تنفيذ وإدارة» فهي عمل تنفيذي يجب رفضه أو تحويله.'},
 {'type':'h','t':'٩) الأثر على استقلالية الوظيفة عبر الزمن'},
 {'type':'p','t':'الخطر لا يأتي من استشارة واحدة، بل من التراكم. وظيفة تقضي ٤٠٪ من ساعاتها في مشاريع استشارية تصبح تدريجيًا جزءًا من الإدارة: تعرف مشاكلها من الداخل، وتتبنى حلولها، ويصعب عليها أن تكتب تقريرًا ينتقد ما شاركت في تصميمه. لذلك تضع الوظائف الناضجة سقفًا للوقت الاستشاري، وتراجع توزيعه سنويًا، وتفصح للمجلس عن أي تحول في طبيعة الدور.'},
 {'type':'p','t':'المؤشر المبكر على التآكل بسيط: هل التقارير الأخيرة تحتوي على ملاحظات جوهرية؟ إذا كانت كل التقارير «لا ملاحظات جوهرية» بينما المخاطر معروفة، فالمشكلة ليست في الأداء بل في الاستقلال والموضوعية.'},
]

en_add = [
 {'type':'h','t':'6) Wording: the practical difference between limited and reasonable assurance'},
 {'type':'p','t':'The difference appears first in the wording. With reasonable assurance the auditor says: “payment controls are designed and operating effectively from January to September”. With limited assurance: “nothing came to our attention that contradicts the policy requirements”. The first is a positive conclusion needing wider evidence; the second is a negative one needing fewer procedures, but it is never to be read as proof that controls are sound.'},
 {'type':'p','t':'That precision is not cosmetic: if the board reads “nothing came to our attention” as a clean bill of health, it has decided on a stronger basis than the assurance given. The auditor therefore states the level and its limits, especially where the matter is high risk or a quick view is wanted before a major decision.'},
 {'type':'p','t':'In practice the level depends on the significance of the matter, the sensitivity of the decision built on the result, the strength of the control system (a strong system supports reasonable assurance with less work), and time and resources. The rule: the bigger the consequence of the decision, the more reasonable assurance and wider evidence are needed.'},
 {'type':'h','t':'7) Who decides the service type, and when to decline'},
 {'type':'p','t':'The service type is not the auditor’s free choice: the charter defines permitted services (Standard 6.2), and the annual plan decides how much time goes to assurance and how much is available for advisory work. Work outside the charter is not a yes-or-no call for the auditor alone; the charter is amended and approved by the board first.'},
 {'type':'p','t':'Declining becomes mandatory in three cases: the work creates self-review that no safeguard can address, it puts the function in the position of advocating a management decision to the board, or it consumes plan resources to the point of threatening high-risk coverage without a board decision. In all three, the decline comes with an alternative that serves the original request.'},
 {'type':'h','t':'8) Quick classification: ten common requests'},
 {'type':'table','title':'Request, classification, decision',
  'head':['Request','Classification','Decision'],
  'rows':[
   ['Assess the effectiveness of procurement controls','Assurance','Accept within the plan'],
   ['Train department heads on payment controls','Advisory','Accept with documented safeguards'],
   ['Comment on the control design of a new system','Advisory','Accept before build, and do not later attest to it'],
   ['Manage a system implementation project','Executive work','Decline with an alternative'],
   ['Assess a supplier’s compliance with service levels','Assurance','Accept'],
   ['Benchmark the organization against the market','Advisory','Accept with a defined scope'],
   ['Investigate an employee breach','Management or legal work','Support, do not lead'],
   ['Assess the risk of an acquisition target','Advisory (due diligence)','Accept without the investment decision'],
   ['Produce the periodic regulatory compliance report','First or second line','Decline, or transfer with an alternative'],
   ['Review the information security of a new application','Assurance','Accept within the plan']]},
 {'type':'p','t':'This table is the fastest way through classification questions: look for “assessment against criteria” (assurance), “help without a conclusion” (advisory), or “run and manage” (executive work to decline or restructure).'},
 {'type':'h','t':'9) The effect on independence over time'},
 {'type':'p','t':'The risk does not come from one advisory engagement but from accumulation. A function spending 40% of its hours on advisory projects gradually becomes part of management: it knows the problems from inside, adopts the solutions, and finds it hard to write a report criticising what it helped design. Mature functions cap advisory time, review its distribution annually, and disclose to the board any shift in the nature of the role.'},
 {'type':'p','t':'The early warning is simple: do recent reports contain any significant findings? If every report says “no significant issues” while risks are known, the problem is not performance but independence and objectivity.'},
]

ar_mcq = [
 {'q':'أي عبارة تمثل استنتاج تأكيد معقول؟',
  'opts':['«لم يصل إلى علمنا ما يخالف السياسة»',
          '«الضوابط مصممة وتعمل بفعالية في الفترة المشمولة»',
          '«نوصي بتحسين الإجراءات»',
          '«لا نتحمل مسؤولية أي خطأ»'],
  'a':1,
  'why':'التأكيد المعقول يُصاغ بإثبات إيجابي مبني على دليل أوسع. العبارة الأولى تأكيد محدود، والثالثة مشورة، والرابعة إخلاء مسؤولية لا صياغة تأكيد.'},
 {'q':'طلب من المراجعة الداخلية إبداء رأي في ضوابط نظام قبل تنفيذه، ثم الشهادة بفعاليته بعد التشغيل. ما التصرف الصحيح؟',
  'opts':['قبول الطلبين لأنهما مرتبطان',
          'قبول الرأي قبل التنفيذ، ورفض الشهادة لاحقًا أو إسنادها لمراجع آخر',
          'رفض الطلبين',
          'قبول الشهادة ورفض الرأي'],
  'a':1,
  'why':'الرأي قبل التنفيذ استشارة مشروعة، أما الشهادة على تصميم شارك فيه فتخلق مراجعة ذاتية. المعالجة: الإسناد لآخر أو الإفصاح الكامل مع ضمانة.'},
 {'q':'وظيفة تخصص ٣٥٪ من وقتها للاستشارات. ما أخطر نتيجة محتملة؟',
  'opts':['ارتفاع التكلفة',
          'تآكل الموضوعية وضعف التقارير الجوهرية تدريجيًا',
          'زيادة عدد العملاء الداخليين',
          'صعوبة إعداد الخطة'],
  'a':1,
  'why':'الوقت الاستشاري الكبير يخلق اعتمادًا مألوفًا ومناصرة، فتتحول التقارير إلى «لا ملاحظات» وتفقد الوظيفة وظيفتها التأكيدية.'},
 {'q':'هل يجوز للمراجع الداخلي قبول خدمة غير مذكورة في الميثاق؟',
  'opts':['نعم إذا وافق المدير المالي',
          'لا؛ تُعدَّل الخدمات في الميثاق وتُعتمد من المجلس أولًا',
          'نعم إذا كانت استشارية فقط',
          'نعم إذا كانت ضمن ساعات العمل'],
  'a':1,
  'why':'الميثاق (6.2) يحدد الخدمات المسموح بها. أي خدمة خارجه تحتاج تعديلًا واعتمادًا من المجلس قبل القبول.'},
]

en_mcq = [
 {'q':'Which statement is a reasonable assurance conclusion?',
  'opts':['“Nothing came to our attention that contradicts the policy”',
          '“The controls are designed and operating effectively during the period”',
          '“We recommend improving the procedures”',
          '“We accept no responsibility for any error”'],
  'a':1,
  'why':'Reasonable assurance is phrased as a positive conclusion based on wider evidence. The first is limited assurance, the third is advice, the fourth is a disclaimer.'},
 {'q':'Internal audit is asked to comment on a system’s controls before build, then to attest to its effectiveness after go-live. What is correct?',
  'opts':['Accept both because they are related',
          'Accept the pre-build view and decline the later attestation, or assign it to another auditor',
          'Decline both',
          'Accept the attestation and decline the view'],
  'a':1,
  'why':'A pre-build view is legitimate advice; attesting to a design you influenced creates self-review. The treatment is reassignment or full disclosure with a safeguard.'},
 {'q':'A function spends 35% of its time on advisory work. What is the most serious likely effect?',
  'opts':['Higher cost',
          'Gradual erosion of objectivity and fewer significant findings',
          'More internal clients',
          'Difficulty preparing the plan'],
  'a':1,
  'why':'Heavy advisory time creates familiarity and advocacy, so reports drift to “no findings” and the function loses its assurance role.'},
 {'q':'May the auditor accept a service not named in the charter?',
  'opts':['Yes, with the CFO’s approval',
          'No; the services are amended in the charter and approved by the board first',
          'Yes, if it is advisory only',
          'Yes, if it fits within working hours'],
  'a':1,
  'why':'The charter (6.2) defines permitted services. Anything outside it requires an amendment approved by the board before acceptance.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
