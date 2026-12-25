# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-08.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٥) مبادئ COSO السبعة عشر في صورة عملية'},
 {'type':'p','t':'المكونات الخمسة تُترجم إلى سبعة عشر مبدأ، والأسئلة لا تحفظها بأرقامها غالبًا بل بسؤالها العملي: هل توجد نزاهة والتزام بالقيم؟ هل المجلس مستقل ويشرف؟ هل الهيكل والصلاحيات واضحة؟ هل هناك كفاءة والتزام؟ هل تُحدد الأهداف بوضوح؟ هل تُحدد المخاطر وتُقيَّم؟ هل تُختار الاستجابات؟ هل تُعمَّم الضوابط على العمليات؟ هل تُحدد مخاطر التغيير؟ هل تُختار ضوابط تقلل المخاطر؟ هل تُعمَّم على الأنظمة؟ هل تُنشر السياسات؟ هل تُجمع معلومات ذات صلة؟ هل تُبلَّغ المسؤوليات؟ هل تُقيَّم النتائج؟ هل تُقيَّم الانحرافات؟ هل يُتابع التصحيح؟'},
 {'type':'p','t':'الطريقة الأسرع في الامتحان: إذا وُصف خلل، صنّفه إلى المكوّن الذي ينتمي إليه. سياسة أخلاقيات ضعيفة = بيئة رقابة. غياب تقييم مخاطر = تقييم مخاطر. تجاوز اعتماد = أنشطة رقابة. معلومات لا تصل للمجلس = معلومات وتواصل. لا مراجعة داخلية ولا مطابقات = متابعة.'},
 {'type':'h','t':'٦) الضوابط الآلية: ما يجب فحصه'},
 {'type':'p','t':'الضابط الآلي لا يُختبر بالعين المجردة. يُختبر بفحص: إعدادات النظام (من يملك التغيير؟)، سجل التغييرات على الإعدادات، صلاحيات الوصول، ثم تشغيل حالة اختبار واحدة للتأكد من أن النظام يمنع فعلًا ما يُفترض أنه يمنعه. هذا ما يسمى اختبار الاختراق المنطقي للضابط.'},
 {'type':'p','t':'خطر خاص بالضوابط الآلية: قد تكون صحيحة اليوم وتصبح معطلة بعد تغيير إعداد بلا موافقة. لذلك تحتاج ضابطًا فوقها: مراجعة دورية لتغييرات الإعدادات، وهي بذاتها ضابط كاشف.'},
 {'type':'h','t':'٧) الأخطاء التي تُصنَّف نتائج في التقارير'},
 {'type':'table','title':'الممارسة، الحكم، والتوصية',
  'head':['الممارسة','الحكم','التوصية'],
  'rows':[
   ['توقيع اعتماد بلا مراجعة مستندات','ضعف فعالية الضابط الوقائي','مراجعة موثقة بعينة إشرافية شهرية'],
   ['مطابقة بنكية تُعدّها نفس من تصدر الشيكات','تعارض أدوار','نقل المطابقة لشخص مستقل'],
   ['لا يوجد سجل لتغييرات صلاحيات النظام','فجوة في ضابط المتابعة','سجل آلي ومراجعة ربع سنوية'],
   ['ضوابط يدوية كثيفة في عملية كبيرة','ضعف كفاءة وخطر خطأ بشري','أتمتة الضوابط الحرجة'],
   ['لا اختبار للضوابط منذ سنتين','غياب متابعة','برنامج اختبار سنوي بمخاطر أساس']]},
]

en_add = [
 {'type':'h','t':'5) The seventeen COSO principles in practical form'},
 {'type':'p','t':'The five components translate into seventeen principles, and questions rarely test the numbers but the practical question: is there integrity and commitment to values? Is the board independent and overseeing? Are structure and authority clear? Is there competence and accountability? Are objectives set clearly? Are risks identified and assessed? Are responses selected? Are controls applied across processes? Are change risks identified? Are controls selected to reduce risk? Are they applied to technology? Are policies communicated? Is relevant information gathered? Are responsibilities communicated? Are results evaluated? Are deviations assessed? Is remediation followed up?'},
 {'type':'p','t':'The fastest exam method: when a defect is described, classify it to its component. A weak ethics policy is the control environment. No risk assessment is risk assessment. An approval bypass is control activities. Information that never reaches the board is information and communication. No internal audit and no reconciliations is monitoring.'},
 {'type':'h','t':'6) Automated controls: what must be examined'},
 {'type':'p','t':'An automated control is not tested by eye. It is tested by examining configuration (who can change it), the change log on that configuration, access rights, and then running one test case to confirm the system actually blocks what it is supposed to block. This is a logical penetration test of the control.'},
 {'type':'p','t':'A risk specific to automated controls: they can be correct today and disabled tomorrow by an unapproved configuration change. That is why they need a control above them: periodic review of configuration changes, which is itself a detective control.'},
 {'type':'h','t':'7) Practices that become findings'},
 {'type':'table','title':'Practice, conclusion, recommendation',
  'head':['Practice','Conclusion','Recommendation'],
  'rows':[
   ['Approval signature without document review','Weak preventive effectiveness','Documented review with a monthly supervisory sample'],
   ['Bank reconciliation prepared by the cheque signer','Role conflict','Move reconciliation to an independent person'],
   ['No log of system access changes','A monitoring gap','Automatic logging and quarterly review'],
   ['Heavy manual controls in a large process','Poor efficiency and human error risk','Automate critical controls'],
   ['No control testing for two years','Absence of monitoring','An annual risk-based testing programme']]},
]

ar_mcq = [
 {'q':'خلل: معلومات لا تصل إلى المجلس عن المخاطر الحرجة. إلى أي مكون من COSO يُصنَّف؟',
  'opts':['بيئة الرقابة','تقييم المخاطر','المعلومات والتواصل','أنشطة الرقابة'],
  'a':2,
  'why':'عدم وصول المعلومات إلى المستوى المناسب خلل في مكون المعلومات والتواصل، ولو كانت الضوابط والتقييم موجودين.'},
 {'q':'كيف يُختبر ضابط آلي يمنع صرفًا بلا اعتماد؟',
  'opts':['بالعين المجردة على الشاشة',
          'بفحص الإعدادات وصلاحيات التغيير وسجل التغييرات وتشغيل حالة اختبار',
          'بمقابلة الموظف المسؤول',
          'بقراءة سياسة الصرف'],
  'a':1,
  'why':'الضابط الآلي يُختبر بفحص إعداداته ومن يملك تغييرها وسجل التغييرات، ثم تشغيل حالة اختبار للتأكد من أنه يمنع فعلًا.'},
]

en_mcq = [
 {'q':'A defect: critical risk information never reaches the board. Which COSO component is it?',
  'opts':['Control environment','Risk assessment','Information and communication','Control activities'],
  'a':2,
  'why':'Information not reaching the right level is an information and communication defect, even where controls and assessment exist.'},
 {'q':'How is an automated control blocking payment without approval tested?',
  'opts':['By looking at the screen',
          'By examining configuration, change access rights, the change log and running a test case',
          'By interviewing the responsible employee',
          'By reading the payment policy'],
  'a':1,
  'why':'An automated control is tested through its configuration, who can change it, its change log, and a live test case confirming it actually blocks the action.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
