# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-03.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٦) الفرق بين ضعف الاستقلالية وضعف الموضوعية في التقييم'},
 {'type':'p','t':'حين يُعطى سيناريو، أول سؤال يجب أن تسأله: هل الخلل في موقع الوظيفة أم في حكم الشخص؟ ضعف الاستقلالية يُعالج بتعديل تنظيمي (خط تقرير، ميزانية، إشراف)، وضعف الموضوعية يُعالج بإجراء على المهمة أو الشخص (استبعاد، إعادة إسناد، إشراف خارجي). الخلط بينهما يؤدي إلى إجابة تبدو منطقية لكنها لا تعالج السبب: نقل المهمة إلى مراجع آخر لا يصلح خط تقرير خاطئًا، وتغيير خط التقرير لا يجعل مراجعًا شارك في التصميم موضوعيًا.'},
 {'type':'h','t':'٧) ماذا يعني «الإفصاح» في المعيار 2.3 عمليًا'},
 {'type':'p','t':'الإفصاح يعني إبلاغ المستوى المناسب — المدير التنفيذي للمراجعة أو المجلس — بوجود ضعف في الموضوعية وطبيعته والضمانة المطبقة. وهو ليس إجراءً شكليًا: يُوثَّق قبل بدء المهمة حين يكون الضعف معروفًا، ويُحدَّث إذا ظهر أثناءها. الإفصاح المتأخر أو الإفصاح الجزئي يضعف الموقف حين يُسأل المراجع لاحقًا: «هل كنت تعلم؟».'},
 {'type':'p','t':'لكن الإفصاح لا يحوّل حكمًا متحيزًا إلى حكم موضوعي. لهذا تفرق المعايير بين حالتين: تهديد يمكن إزالته (يُزال بالاستبعاد أو الإشراف الخارجي)، وتهديد لا يمكن إزالته (يُفصح عنه ويُدار). الحالة الأولى لا تُقبل فيها «معالجة بالإفصاح» لأنها تترك الخطر قائمًا.'},
 {'type':'h','t':'٨) نموذج الخطوط الثلاثة: كيف يُستخدم في التقييم'},
 {'type':'p','t':'عند تقييم وظيفة مراجعة داخلية، يُسأل: هل تقوم بأي عمل من أعمال الخط الأول أو الثاني؟ إذا كانت تشغّل ضوابط، أو تُعدّ تقارير إدارية دورية، أو تشارك في لجان قرار، فهي خرجت من موقع الخط الثالث ولو بقي اسمها. وإذا كانت الإدارة لا تملك المخاطر ولا تديرها، فالخط الأول غائب، وهذا خلل حوكمة لا يعوّضه نشاط المراجعة الداخلية.'},
 {'type':'p','t':'الأثر العملي واضح في الخطة: كل ساعة تُصرف على عمل خط أول أو ثانٍ تُسحب من تغطية المخاطر. لهذا يقيس المراجع الناضج نسبة وقته المخصص للعمل التنفيذي ويعرضها على المجلس سنويًا، لأنها مؤشر مباشر على سلامة الموقع.'},
 {'type':'table','title':'الخلل، نوعه، والمعالجة',
  'head':['الخلل','النوع','المعالجة'],
  'rows':[
   ['تقرير وظيفي إلى المدير المالي','استقلالية','تعديل خط التقرير إلى المجلس'],
   ['ميزانية يقرّها من يُراجع','استقلالية','إشراف المجلس على الموارد'],
   ['مراجع صمّم ضابطًا ويقيمه','موضوعية','إعادة إسناد التقييم'],
   ['مراجع يقيم عمل قريب له','موضوعية','استبعاد أو تدوير'],
   ['الوظيفة تُعدّ تقارير امتثال دورية','موقع (خط ثالث)','نقل العمل أو رفضه ببديل'],
   ['قناة إبلاغ تمر بالإدارة المعنية','حوكمة/استقلالية','قناة مستقلة بإشراف المجلس']]},
]

en_add = [
 {'type':'h','t':'6) Independence impairments versus objectivity impairments'},
 {'type':'p','t':'When a scenario is given, the first question is whether the flaw is in the function’s position or in the individual’s judgement. Independence is fixed by an organizational change (reporting line, budget, oversight); objectivity is fixed by an action on the engagement or the person (exclusion, reassignment, external supervision). Mixing the two produces plausible but ineffective answers: reassigning an engagement does not fix a wrong reporting line, and changing the reporting line does not make an auditor who designed the control objective.'},
 {'type':'h','t':'7) What “disclosure” means in practice under Standard 2.3'},
 {'type':'p','t':'Disclosure means telling the appropriate level — the CAE or the board — that an objectivity impairment exists, its nature and the safeguard applied. It is not a formality: it is documented before the engagement where the impairment is known, and updated if one emerges during it. Late or partial disclosure weakens the position when the auditor is later asked, “did you know?”.'},
 {'type':'p','t':'But disclosure does not turn a biased judgement into an objective one. That is why the Standards separate two situations: a threat that can be removed (removed by exclusion or external supervision), and a threat that cannot (disclosed and managed). In the first, “handling it by disclosure” is not acceptable, because the threat remains.'},
 {'type':'h','t':'8) Using the Three Lines Model in assessment'},
 {'type':'p','t':'Assessing an internal audit function starts with one question: does it perform any first- or second-line work? If it operates controls, produces routine management reports or sits on decision committees, it has left the third-line position whatever its title says. And if management neither owns nor manages risk, the first line is missing, which is a governance defect that internal audit activity cannot compensate for.'},
 {'type':'p','t':'The practical effect shows in the plan: every hour spent on first- or second-line work is withdrawn from risk coverage. A mature auditor therefore measures the share of time spent on executive work and reports it to the board annually, because it is a direct indicator of positional health.'},
 {'type':'table','title':'The flaw, its type and the treatment',
  'head':['Flaw','Type','Treatment'],
  'rows':[
   ['Functional line to the CFO','Independence','Move the line to the board'],
   ['A budget approved by the audited','Independence','Board oversight of resources'],
   ['An auditor designed a control and assesses it','Objectivity','Reassign the assessment'],
   ['An auditor assesses a relative’s work','Objectivity','Exclude or rotate'],
   ['The function produces routine compliance reports','Position (third line)','Transfer the work or decline with an alternative'],
   ['A reporting channel routed through the management concerned','Governance/independence','An independent channel overseen by the board']]},
]

ar_mcq = [
 {'q':'أي إجراء يعالج ضعف الاستقلالية (لا الموضوعية)؟',
  'opts':['استبعاد مراجع من المهمة',
          'تعديل خط التقرير الوظيفي إلى المجلس',
          'إعادة إسناد المهمة لمراجع آخر',
          'إشراف خارجي على المهمة'],
  'a':1,
  'why':'الاستقلالية مسألة موقع تنظيمي، فتُعالج بتعديل خط التقرير أو الإشراف على الموارد. الخيارات الأخرى تعالج تهديدات موضوعية على مستوى المهمة أو الشخص.'},
 {'q':'متى يكون الإفصاح عن ضعف الموضوعية غير كافٍ وحده؟',
  'opts':['عندما يكون الضعف معروفًا مسبقًا',
          'عندما يمكن إزالة الضعف بإعادة الإسناد أو الإشراف الخارجي',
          'عندما يكون الضعف بسيطًا',
          'عندما يوافق المدير المالي'],
  'a':1,
  'why':'المعايير تطلب إزالة التهديد أولًا حين يكون ذلك ممكنًا. الإفصاح يُستخدم عندما يتعذر الإزالة، لا بديلًا عن إجراء متاح.'},
]

en_mcq = [
 {'q':'Which action addresses an independence impairment rather than an objectivity one?',
  'opts':['Excluding an auditor from the engagement',
          'Moving the functional reporting line to the board',
          'Reassigning the engagement to another auditor',
          'External supervision of the engagement'],
  'a':1,
  'why':'Independence is positional, so it is fixed by the reporting line or resource oversight. The other options address objectivity threats at engagement or individual level.'},
 {'q':'When is disclosure of an objectivity impairment insufficient on its own?',
  'opts':['When the impairment is known in advance',
          'When the impairment can be removed by reassignment or external supervision',
          'When the impairment is minor',
          'When the CFO agrees'],
  'a':1,
  'why':'The Standards require removing the threat first where possible. Disclosure is for threats that cannot be removed, not a substitute for an available action.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
