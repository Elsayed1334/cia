# -*- coding: utf-8 -*-
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1-09.json')
d = json.load(open(p, encoding='utf-8'))

ar_add = [
 {'type':'h','t':'٤) تحليل البيانات كأداة كشف'},
 {'type':'p','t':'الغش يترك أثرًا رقميًا: مورد يتكرر رقم حسابه مع موظف، فاتورة بنفس المبلغ والتاريخ، دفعات مقربة (١٠٠٬٠٠٠ بالضبط) في نهاية الشهر، أو مستخدم يعتمد معاملات خارج ساعات العمل. تحليل المجتمع كاملًا يكشف هذه الأنماط في دقائق، بينما العينة الصغيرة قد تمر عليها سنوات دون أن تراها.'},
 {'type':'p','t':'الاختبارات الخمسة الأكثر فاعلية: التكرار (نفس الفاتورة أو المبلغ)، والتطابق (عنوان أو حساب أو هاتف مشترك)، والتوقيت (قبل الإغلاق أو في العطلات)، والحدود (معاملات تحت حد الاعتماد مباشرة)، والانحراف (سعر أعلى من متوسط السوق). كل اختبار يحتاج بيانات نظيفة، ولذلك تُنظَّف البيانات قبل التحليل وتُوثَّق خطوات التنظيف.'},
 {'type':'h','t':'٥) الغش في القوائم المالية: مؤشرات المراجع الداخلي'},
 {'type':'p','t':'غش القوائم لا يُكتشف بفحص قيود الصرف، بل بتحليل العلاقات: نمو الإيراد بلا نمو في التدفق النقدي، ارتفاع الذمم المدينة أسرع من المبيعات، مصاريف مرسملة تزيد بينما الإيراد ثابت، تغير في تقديرات بلا مبرر، أو معاملات في آخر يوم من السنة. هذه المؤشرات لا تعني غشًا، لكنها تعني سؤالًا مشروعًا: لماذا يتحرك هذا الرقم بهذا الاتجاه؟'},
 {'type':'h','t':'٦) مؤشر الخطر مقابل الدليل'},
 {'type':'table','title':'التدرج من المؤشر إلى الدليل',
  'head':['المرحلة','ما لديك','ما يلزم'],
  'rows':[
   ['مؤشر','نمط في البيانات أو شكوى','سياق ومقارنة بمصادر أخرى'],
   ['احتمال','مؤشرات مترابطة تشير لاتجاه واحد','مستندات أصلية وتحليل موسّع'],
   ['دليل','مستندات وسجلات تؤكد الواقعة','توثيق وسلسلة حفظ'],
   ['إثبات','اعتراف أو حكم أو تقرير تحقيق','إجراء قانوني/تأديبي']]},
]

en_add = [
 {'type':'h','t':'4) Data analytics as a detection tool'},
 {'type':'p','t':'Fraud leaves a digital trace: a supplier sharing a bank account with an employee, an invoice with the same amount and date, round-sum payments (exactly 100,000) at month-end, or a user approving transactions outside working hours. Full-population analysis finds these patterns in minutes, while a small sample can miss them for years.'},
 {'type':'p','t':'The five most effective tests: duplication (same invoice or amount), matching (shared address, account or phone), timing (before close or during holidays), thresholds (transactions just under an approval limit), and outliers (a price above the market average). Each needs clean data, so data is normalised before analysis and the steps are documented.'},
 {'type':'h','t':'5) Financial statement fraud: the auditor’s indicators'},
 {'type':'p','t':'Financial statement fraud is not found by testing payment entries but by analysing relationships: revenue growth with no matching cash flow, receivables rising faster than sales, capitalised costs rising while revenue is flat, estimates changed with no rationale, or transactions on the last day of the year. These indicators are not proof, but they are a legitimate question: why is this number moving in this direction?'},
 {'type':'h','t':'6) Indicator versus evidence'},
 {'type':'table','title':'The progression from indicator to evidence',
  'head':['Stage','What you have','What is needed'],
  'rows':[
   ['Indicator','A data pattern or a complaint','Context and comparison with other sources'],
   ['Likelihood','Interlocking indicators pointing one way','Original documents and extended analysis'],
   ['Evidence','Documents and records confirming the event','Documentation and chain of custody'],
   ['Proof','A confession, a ruling or an investigation report','Legal or disciplinary action']]},
]

ar_mcq = [
 {'q':'أي اختبار بيانات يكشف معاملات صُممت لتجنّب حد الاعتماد؟',
  'opts':['اختبار التكرار',
          'اختبار الحدود: المعاملات التي تقع تحت الحد مباشرة',
          'اختبار التوقيت',
          'اختبار الانحراف'],
  'a':1,
  'why':'اختبار الحدود يبحث عن القيم التي تقع تحت حد الاعتماد بقليل، وهو نمط شائع لتجنّب الموافقة الأعلى.'},
 {'q':'نمو الإيراد ٢٥٪ مع ثبات التدفق النقدي التشغيلي. ما التفسير الأنسب؟',
  'opts':['دليل قاطع على غش',
          'مؤشر يستدعي فحص جودة الإيراد والذمم المدينة',
          'أمر طبيعي دائمًا',
          'خطأ في القوائم'],
  'a':1,
  'why':'الفجوة بين الإيراد والنقد مؤشر على جودة الإيراد (بيع على الحساب، إيراد مبكر). يستدعي فحصًا لا إدانة.'},
]

en_mcq = [
 {'q':'Which data test exposes transactions designed to avoid an approval limit?',
  'opts':['Duplication testing',
          'Threshold testing: transactions just under the limit',
          'Timing testing',
          'Outlier testing'],
  'a':1,
  'why':'Threshold testing looks for values just below an approval limit, a common pattern for avoiding higher approval.'},
 {'q':'Revenue grows 25% while operating cash flow is flat. What is the best interpretation?',
  'opts':['Conclusive proof of fraud',
          'An indicator calling for a review of revenue quality and receivables',
          'Always normal',
          'An error in the statements'],
  'a':1,
  'why':'A revenue-to-cash gap is an indicator of revenue quality issues (credit sales, early recognition). It calls for review, not a conclusion.'},
]

d['sections'][1]['ar'].extend(ar_add)
d['sections'][1]['en'].extend(en_add)
d['ar']['mcq'].extend(ar_mcq)
d['en']['mcq'].extend(en_mcq)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('expanded', p)
