# -*- coding: utf-8 -*-
"""القسم الثاني من CRMA: حوكمة إدارة المخاطر (٢٥٪)."""

SUB_AR = ('أطر الحوكمة والمخاطر والرقابة وكيف تُطبَّق على المؤسسة، وثقافة المخاطر ونبرة القمة، '
          'ثم دمج إدارة المخاطر في الاستراتيجية والأداء والأنظمة التشغيلية، والاستجابة للمخاطر الناشئة، '
          'وفاعلية تقارير المخاطر إلى أصحاب المصلحة.')
SUB_EN = ('Governance, risk and control frameworks and how they are applied in the organisation, risk culture and tone at the top, '
          'then integrating risk management into strategy, performance and operating systems, responding to emerging risks, '
          'and the effectiveness of risk reporting to stakeholders.')

TREE_AR = [
    {'t': 'الأطر', 'kids': [
        {'t': 'COSO ERM 2017', 'kids': ['الحوكمة والثقافة', 'الاستراتيجية ووضع الأهداف', 'الأداء', 'المراجعة والتعديل', 'المعلومات والتواصل والتبليغ']},
        {'t': 'ISO 31000:2018', 'kids': ['المبادئ', 'الإطار', 'العملية: تحديد، تحليل، تقييم، معالجة، متابعة']},
        {'t': 'نموذج الخطوط الثلاثة', 'kids': ['الخط الأول: التشغيل يملك الخطر', 'الخط الثاني: المخاطر والامتثال', 'الخط الثالث: المراجعة الداخلية']},
        {'t': 'COSO للرقابة الداخلية 2013', 'kids': ['بيئة الرقابة', 'تقييم المخاطر', 'أنشطة الرقابة', 'المعلومات والتواصل', 'المتابعة']},
    ]},
    {'t': 'الحوكمة', 'kids': [
        {'t': 'الأدوار', 'kids': ['المجلس', 'لجنة المخاطر', 'لجنة المراجعة', 'المدير التنفيذي', 'مدير المخاطر']},
        {'t': 'الأدوات', 'kids': ['سياسة المخاطر', 'شهية المخاطر وحدود التحمل', 'ميثاق إدارة المخاطر', 'تفويض السلطات']},
    ]},
    {'t': 'الثقافة', 'kids': ['نبرة القمة', 'الحوافز والسلوك', 'الإبلاغ عن المخاطر دون خوف', 'قياس الثقافة وأثرها على المنظومة']},
    {'t': 'الدمج', 'kids': [
        {'t': 'في الاستراتيجية', 'kids': ['المخاطر قبل الأهداف', 'اختبار الشهية أمام البدائل']},
        {'t': 'في الأداء', 'kids': ['مؤشرات المخاطر', 'ربطها بالحوافز والموازنة']},
        {'t': 'في الأنظمة التشغيلية', 'kids': ['حدود المخاطر في العمليات', 'مخاطر المشاريع والتغيير']},
        {'t': 'المخاطر الناشئة', 'kids': ['مسح بيئي مستمر', 'سيناريوهات', 'مراجعة الشهية']},
        {'t': 'التقارير', 'kids': ['خطر + استجابة + أداء + ثقافة', 'ملاءمتها للجمهور']},
    ]},
]

TREE_EN = [
    {'t': 'Frameworks', 'kids': [
        {'t': 'COSO ERM 2017', 'kids': ['Governance and culture', 'Strategy and objective-setting', 'Performance', 'Review and revision', 'Information, communication and reporting']},
        {'t': 'ISO 31000:2018', 'kids': ['Principles', 'Framework', 'Process: identify, analyse, evaluate, treat, monitor']},
        {'t': 'Three Lines Model', 'kids': ['First line: operations own the risk', 'Second line: risk and compliance', 'Third line: internal audit']},
        {'t': 'COSO Internal Control 2013', 'kids': ['Control environment', 'Risk assessment', 'Control activities', 'Information and communication', 'Monitoring']},
    ]},
    {'t': 'Governance', 'kids': [
        {'t': 'Roles', 'kids': ['Board', 'Risk committee', 'Audit committee', 'Chief executive', 'Chief risk officer']},
        {'t': 'Instruments', 'kids': ['Risk policy', 'Risk appetite and tolerance limits', 'Risk management charter', 'Delegated authority']},
    ]},
    {'t': 'Culture', 'kids': ['Tone at the top', 'Incentives and behaviour', 'Speaking up about risk without fear', 'Measuring culture and its effect on the system']},
    {'t': 'Integration', 'kids': [
        {'t': 'Into strategy', 'kids': ['Risks before objectives', 'Testing appetite against alternatives']},
        {'t': 'Into performance', 'kids': ['Risk indicators', 'Linked to incentives and budgeting']},
        {'t': 'Into operating systems', 'kids': ['Risk limits in operations', 'Project and change risk']},
        {'t': 'Emerging risks', 'kids': ['Continuous environmental scanning', 'Scenarios', 'Revisiting appetite']},
        {'t': 'Reporting', 'kids': ['Risk + response + performance + culture', 'Fit for the audience']},
    ]},
]

SECTIONS = [
    ('الأطر: لماذا توجد وكيف تُستخدم', 'Frameworks: why they exist and how they are used', [
        {'type': 'p', 't': 'الإطار ليس قانونًا، بل لغة مشتركة. حين تقول «الحوكمة والثقافة» في إطار COSO ERM يفهم الجميع ما تعني، وحين تقول «تحديد المخاطر ثم تحليلها ثم تقييمها» في ISO 31000 يفهم الجميع ترتيب الخطوات. الفائدة الحقيقية أن الحكم يصبح قابلًا للمقارنة بين سنة وسنة وبين وحدة وأخرى.'},
        {'type': 'table', 'title': 'الإطاران الأساسيان', 'head': ['الوجه', 'COSO ERM 2017', 'ISO 31000:2018'],
         'rows': [['البنية', 'خمسة مكونات و٢٠ مبدأ', 'مبادئ وإطار وعملية'],
                  ['التركيز', 'ربط المخاطر بالاستراتيجية والأداء', 'عملية عامة قابلة للتطبيق في أي مؤسسة'],
                  ['المخرج العملي', 'لغة مجالس الإدارة واللجان', 'خطوات التقييم والمعالجة والمتابعة'],
                  ['الاستخدام الشائع', 'الشركات والقطاع المالي', 'المعيار الدولي العام والقطاع العام']]},
        {'type': 'p', 't': 'لا يوجد إطار «صحيح» وإطار «خاطئ». الخطأ أن تختار إطارًا ثم تتعامل معه كقائمة تُملأ. الإطار يوجّه السؤال، والعمل الحقيقي أن تُطبّقه على مخاطر مؤسستك أنت.'},
        {'type': 'note', 't': 'في الامتحان: إذا سألوك أي إطار «يفضّل»، فالجواب يعتمد على غرض المؤسسة؛ والخطأ هو تفضيل إطار دون سبب مرتبط بالسياق.'},
    ], [
        {'type': 'p', 't': 'A framework is not a law but a shared language. When you say “governance and culture” in COSO ERM everyone understands what you mean, and when you say “identify, analyse, evaluate” in ISO 31000 everyone understands the order of steps. The real benefit is that judgement becomes comparable year to year and unit to unit.'},
        {'type': 'table', 'title': 'The two core frameworks', 'head': ['Face', 'COSO ERM 2017', 'ISO 31000:2018'],
         'rows': [['Structure', 'Five components, 20 principles', 'Principles, framework and process'],
                  ['Focus', 'Linking risk to strategy and performance', 'A general process applicable to any organisation'],
                  ['Practical output', 'The language of boards and committees', 'The steps of assessment, treatment and monitoring'],
                  ['Common use', 'Corporates and financial sector', 'The general international standard and public sector']]},
        {'type': 'p', 't': 'There is no “right” framework and “wrong” framework. The error is to choose one and then treat it as a checklist to fill. A framework directs the question; the real work is applying it to your own organisation’s risks.'},
        {'type': 'note', 't': 'In the exam: if asked which framework is “preferred”, the answer depends on the organisation’s purpose; preferring one with no contextual reason is the error.'},
    ]),

    ('نموذج الخطوط الثلاثة', 'The Three Lines Model', [
        {'type': 'p', 't': 'الخط الأول: التشغيل. هو من يملك الخطر لأنه من يخلقه ويديره يوميًا. الخط الثاني: وظائف المخاطر والامتثال، تضع الأطر وتراقب وتنصح. الخط الثالث: المراجعة الداخلية، تؤكّد للجنة والمجلس أن الخطين الأول والثاني يعملان. والخلط بينها هو أكثر سبب لتدهور منظومة المخاطر.'},
        {'type': 'table', 'title': 'من يفعل ماذا', 'head': ['الخط', 'المسؤولية', 'المخرج'],
         'rows': [['الأول', 'يملك الخطر ويستجيب له', 'ضوابط تشغيلية وأدلة تنفيذ'],
                  ['الثاني', 'أطر وسياسات ومراقبة ومساندة', 'تقارير وضع المخاطر والامتثال'],
                  ['الثالث', 'تأكيد مستقل', 'رأي المراجعة الداخلية للجنة']]},
        {'type': 'p', 't': 'الحوكمة السليمة تفصل بين الثلاثة في التبعية والتقارير. لو كان الخط الثاني هو من يؤكّد على نفسه، أو كان الخط الثالث يشارك في تشغيل الضوابط، صار التأكيد دائريًا ولا يعني شيئًا.'},
        {'type': 'note', 't': 'نموذج الخطوط الثلاثة ليس تنظيمًا إداريًا جامدًا؛ هو توزيع للمسؤولية. مؤسسة صغيرة قد تجمع الأدوار في أشخاص، لكن الفصل يبقى مطلوبًا في الحكم والتقارير.'},
    ], [
        {'type': 'p', 't': 'First line: operations. It owns the risk because it creates and manages it daily. Second line: risk and compliance functions, which set frameworks, monitor and advise. Third line: internal audit, which assures the board and committee that the first two lines work. Confusing the three is the most common reason a risk system decays.'},
        {'type': 'table', 'title': 'Who does what', 'head': ['Line', 'Responsibility', 'Output'],
         'rows': [['First', 'Owns the risk and responds to it', 'Operating controls and evidence of operation'],
                  ['Second', 'Frameworks, policies, monitoring and support', 'Risk and compliance position reports'],
                  ['Third', 'Independent assurance', 'Internal audit’s opinion to the committee']]},
        {'type': 'p', 't': 'Sound governance separates the three in reporting lines and accountability. If the second line assures on itself, or the third line helps run the controls, assurance becomes circular and means nothing.'},
        {'type': 'note', 't': 'The Three Lines Model is not a rigid org chart; it is an allocation of responsibility. A small organisation may combine roles in people, but the separation in judgement and reporting still applies.'},
    ]),

    ('أدوات الحوكمة: السياسة والشهية والتفويض', 'Governance instruments: policy, appetite, delegated authority', [
        {'type': 'p', 't': 'الحوكمة تحتاج أدوات مكتوبة، لأن الشفهي يضيع عند أول تغيير في الإدارة. أهم ثلاث: سياسة المخاطر، وشهية المخاطر بحدود تحمل، وتفويض السلطات.'},
        {'type': 'table', 'title': 'الأداة وما تجيب عنه', 'head': ['الأداة', 'السؤال الذي تجيب عنه'],
         'rows': [['سياسة المخاطر', 'كيف نتعامل مع المخاطر ومن المسؤول ومتى نُصعّد؟'],
                  ['شهية المخاطر', 'كم خطر نقبل في كل مجال قبل أن نتوقف؟'],
                  ['حدود التحمل', 'ما الحد الذي لا يجوز تجاوزه في وحدة أو منتج؟'],
                  ['تفويض السلطات', 'من يستطيع قبول خطر أو الموافقة على استثناء؟']]},
        {'type': 'h', 't': 'الشهية ليست رقمًا واحدًا'},
        {'type': 'p', 't': 'المؤسسة قد تقبل مخاطرة عالية في الابتكار ومخاطرة منخفضة جدًا في الامتثال. لهذا تُكتب الشهية لكل فئة على حدة، وإلا صارت عبارة عامة لا تمنع شيئًا. والمراجع يسأل: هل القرارات الفعلية التزمت بالشهية المكتوبة أم تجاوزتها بصمت؟'},
        {'type': 'note', 't': 'علامة إنذار متكررة: شهية مكتوبة بلا حدود كمية، فلا يمكن إثبات تجاوزها ولا الالتزام بها.'},
    ], [
        {'type': 'p', 't': 'Governance needs written instruments, because the verbal version disappears at the first change of management. The three that matter most: the risk policy, risk appetite with tolerance limits, and delegated authority.'},
        {'type': 'table', 'title': 'The instrument and the question it answers', 'head': ['Instrument', 'The question it answers'],
         'rows': [['Risk policy', 'How do we handle risk, who is responsible, when do we escalate?'],
                  ['Risk appetite', 'How much risk do we accept in each area before we stop?'],
                  ['Tolerance limits', 'What level must not be exceeded in a unit or a product?'],
                  ['Delegated authority', 'Who may accept a risk or approve an exception?']]},
        {'type': 'h', 't': 'Appetite is not one number'},
        {'type': 'p', 't': 'An organisation may accept high risk in innovation and very low risk in compliance. Appetite is therefore written per category; otherwise it becomes a general statement that prevents nothing. The auditor asks: did actual decisions stay inside the written appetite, or breach it quietly?'},
        {'type': 'note', 't': 'A recurring warning sign: a written appetite with no quantitative limits, so neither breach nor compliance can be demonstrated.'},
    ]),

    ('ثقافة المخاطر: نبرة القمة وما تحتها', 'Risk culture: tone at the top and beneath it', [
        {'type': 'p', 't': 'الثقافة ليست شعارًا؛ هي ما يحدث فعليًا حين يظهر خطر مزعج. هل يُرفع فورًا أم يُؤجَّل حتى يصير أزمة؟ ومن يرفعه: هل يُكافأ أم يُعاقب؟ المنهج يطلب تقييم عناصر الثقافة الأساسية: الإشراف على المخاطر، ونبرة القمة، وأثرها على بيئة الرقابة واستراتيجية المخاطر.'},
        {'type': 'table', 'title': 'مؤشرات ثقافة سليمة وأخرى معطوبة', 'head': ['المؤشر', 'ثقافة سليمة', 'ثقافة معطوبة'],
         'rows': [['الإبلاغ عن خطر', 'يُشكر صاحبه ولو أخطأ', 'يُسأل: لماذا لم تتحمل؟'],
                  ['الحوافز', 'تربط الأداء بالمخاطر', 'تكافئ النمو بغض النظر عن الخطر'],
                  ['القرارات', 'تُسجَّل مخاطرها قبل الموافقة', 'تُبرَّر بعد التنفيذ'],
                  ['الاستثناءات', 'تُوثَّق وتُراقب', 'تُمنح شفهيًا وتتكرر']]},
        {'type': 'p', 't': 'كيف يقيس المراجع الثقافة؟ بالمقابلات والاستبيانات ومراجعة محاضر الاجتماعات وسجل الاستثناءات ومقارنة ما يُقال بما يُفعل. وأقوى دليل هو التناقض: سياسة تقول «لا استثناءات» وسجل يظهر استثناءات شهرية.'},
        {'type': 'note', 't': 'لا يوجد مقياس واحد للثقافة. الشاهد الحقيقي هو السلوك عند الضغط: ماذا حدث آخر مرة ظهر فيها خطر كبير في وقت حرج؟'},
    ], [
        {'type': 'p', 't': 'Culture is not a slogan; it is what actually happens when an uncomfortable risk appears. Is it escalated at once or postponed until it becomes a crisis? And what happens to whoever raised it: are they rewarded or punished? The syllabus asks for an assessment of core culture elements: risk oversight, tone at the top, and their effect on the control environment and the risk strategy.'},
        {'type': 'table', 'title': 'Signals of a sound and a damaged culture', 'head': ['Signal', 'Sound culture', 'Damaged culture'],
         'rows': [['Raising a risk', 'The person is thanked, even if wrong', 'They are asked why they could not absorb it'],
                  ['Incentives', 'Performance is tied to risk', 'Growth is rewarded regardless of risk'],
                  ['Decisions', 'Risks are recorded before approval', 'Justified after execution'],
                  ['Exceptions', 'Documented and monitored', 'Granted verbally and repeated']]},
        {'type': 'p', 't': 'How does the auditor measure culture? Interviews, surveys, reading minutes, the exceptions log, and comparing what is said with what is done. The strongest evidence is contradiction: a policy saying “no exceptions” beside a log showing monthly exceptions.'},
        {'type': 'note', 't': 'There is no single culture metric. The real witness is behaviour under pressure: what happened the last time a large risk appeared at an inconvenient moment?'},
    ]),

    ('دمج المخاطر في الاستراتيجية', 'Integrating risk into strategy', [
        {'type': 'p', 't': 'المخاطر لا تُضاف بعد وضع الاستراتيجية؛ تُقرأ قبلها. المنهج يطلب تقييم التزام الإدارة بدمج أهداف المخاطر في وضع الاستراتيجية وفي إدارة الأداء والأنظمة التشغيلية. الدمج يعني أن كل بديل استراتيجي يُقاس بمخاطره قبل اختياره.'},
        {'type': 'ol', 'items': [
            'قبل الهدف: ما المخاطر التي تهدد هذا الهدف؟ وهل هي داخل الشهية؟',
            'أثناء الخطة: هل الموارد والموازنة تغطي الاستجابة المطلوبة؟',
            'أثناء التنفيذ: هل مؤشرات المخاطر تُقرأ مع مؤشرات الأداء في نفس اللوحة؟',
            'بعد النتيجة: هل راجعنا الشهية بناءً على ما تعلّمناه؟']},
        {'type': 'p', 't': 'الفشل الشائع: خطة استراتيجية طموحة وسجل مخاطر منفصل يخص إدارة المخاطر وحدها. المؤشر على عدم الدمج أن أهداف الخطة لا تظهر في السجل، وأن المخاطر الكبرى في السجل لا تظهر في قرارات الموازنة.'},
        {'type': 'note', 't': 'سؤال امتحاني متكرر: «أين تبدأ إدارة المخاطر؟» الجواب: عند وضع الأهداف، لا بعدها.'},
    ], [
        {'type': 'p', 't': 'Risk is not added after the strategy is set; it is read before it. The syllabus asks for an assessment of management’s commitment to integrating risk objectives into strategy setting, performance management and operating systems. Integration means every strategic option is measured against its risks before it is chosen.'},
        {'type': 'ol', 'items': [
            'Before the objective: what risks threaten it, and are they inside appetite?',
            'During the plan: do resources and budget cover the required response?',
            'During execution: are risk indicators read on the same dashboard as performance indicators?',
            'After the result: did we revisit appetite in light of what we learned?']},
        {'type': 'p', 't': 'The common failure: an ambitious strategy and a separate register that belongs to the risk function alone. The signal of non-integration is that the plan’s objectives never appear in the register, and the register’s largest risks never appear in budget decisions.'},
        {'type': 'note', 't': 'A frequent exam question: where does risk management begin? At objective-setting, not after it.'},
    ]),

    ('المخاطر الناشئة والتقارير المتكاملة', 'Emerging risks and integrated reporting', [
        {'type': 'p', 't': 'المخاطر الناشئة هي ما لم يظهر في السجل بعد لكنه يتحرك: تقنية جديدة، تنظيم جديد، تغيّر سلوك عميل، اعتماد على مورد واحد. المنهج يطلب تقييم قدرة المؤسسة على تحديدها والاستجابة لها، وتقييم فاعلية تقارير المخاطر المتكاملة.'},
        {'type': 'table', 'title': 'ما يجب أن يحمله تقرير المخاطر', 'head': ['العنصر', 'لماذا'],
         'rows': [['الخطر نفسه', 'ليعرف القارئ ما نتحدث عنه بلا غموض'],
                  ['الاستجابة وحالتها', 'لأن الخطر المفتوح بلا استجابة هو خبر لا تقرير'],
                  ['الأداء', 'لأن اتجاه الخطر أهم من قيمته اليوم'],
                  ['الثقافة والمخاطر الناشئة', 'لأن ما لا يُقاس بعد قد يكون الأهم'],
                  ['الجمهور المستهدف', 'المجلس يحتاج قرارًا، والإدارة تحتاج تفصيلًا']]},
        {'type': 'h', 't': 'علامات تقرير ضعيف'},
        {'type': 'ul', 'items': [
            'قوائم طويلة بلا ترتيب أولوية.',
            'أرقام بلا اتجاه ولا مقارنة بالفترة السابقة.',
            'استجابات بلا مسؤول ولا تاريخ.',
            'غياب المخاطر التي تكلّمت عنها الإدارة في اجتماعات أخرى.']},
        {'type': 'note', 't': 'التقرير الجيد يجيب عن ثلاثة أسئلة: ما أهم ما يهددنا الآن؟ ما الذي نفعلـه؟ وهل ما نفعله يعمل؟'},
    ], [
        {'type': 'p', 't': 'Emerging risks are what has not reached the register yet but is moving: a new technology, a new regulation, a shift in customer behaviour, dependence on one supplier. The syllabus asks for an assessment of the organisation’s ability to identify and respond to them, and of the effectiveness of integrated risk reporting.'},
        {'type': 'table', 'title': 'What a risk report must carry', 'head': ['Element', 'Why'],
         'rows': [['The risk itself', 'So the reader knows exactly what is meant'],
                  ['The response and its status', 'An open risk with no response is news, not a report'],
                  ['Performance', 'The direction of the risk matters more than today’s value'],
                  ['Culture and emerging risks', 'What cannot yet be measured may be what matters most'],
                  ['The intended audience', 'The board needs a decision; management needs detail']]},
        {'type': 'h', 't': 'Signs of a weak report'},
        {'type': 'ul', 'items': [
            'Long lists with no prioritisation.',
            'Numbers with no trend and no prior-period comparison.',
            'Responses with no owner and no date.',
            'The absence of risks management discussed in other meetings.']},
        {'type': 'note', 't': 'A good report answers three questions: what threatens us most now, what are we doing, and is what we are doing working?'},
    ]),

    ('حالات عملية بعين المراجع', 'Practice cases through the auditor’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: سياسة بلا استثناءات وسجل مليء بها'},
        {'type': 'p', 't': 'الوضع: السياسة تقول إن الاستثناءات تحتاج موافقة لجنة المخاطر، والسجل يظهر ٢٢ استثناءً في السنة كلها بموافقة شفهية من مدير المخاطر. تفكير المراجع: المشكلة ليست في عدد الاستثناءات بل في غياب المسار. يبدأ بالاستثناءات الأكبر أثرًا، يطلب مبررها، ويسأل هل عُرضت على اللجنة. النتيجة: الضعف في الالتزام بالحوكمة المكتوبة، وهو أخطر من الاستثناء نفسه.'},
        {'type': 'h', 't': 'الحالة الثانية: شهية مخاطر واحدة لكل المؤسسة'},
        {'type': 'p', 't': 'الوضع: الشهية مكتوبة بأن المؤسسة «تتحمل مخاطر متوسطة»، ووحدتان تعملان بسلوك مختلف تمامًا: وحدة ترفض أي خطر جديد، وأخرى تدخل أسواقًا غير منظمة. تفكير المراجع: العبارة العامة لا توجّه أحدًا. يسأل عن حدود كمية لكل فئة، ويقارن القرارات الفعلية بها. النتيجة: الشهية موجودة على الورق ولا تعمل كأداة قرار.'},
        {'type': 'h', 't': 'الحالة الثالثة: تقرير يقول كل شيء ولا يقول شيئًا'},
        {'type': 'p', 't': 'الوضع: تقرير المخاطر للجنة ٤٠ صفحة، فيه ٩٠ خطرًا بلا ترتيب أولوية ولا اتجاه. تفكير المراجع: التقرير لا يساعد على قرار. يقترح ترتيبًا بأهم عشرة، واتجاهًا مقارنةً بالفترة السابقة، ومسؤولًا وتاريخًا لكل استجابة. ويقيس فاعلية التقرير بسؤال واحد: هل استخدمته اللجنة في قرار يمكن تتبعه؟'},
        {'type': 'note', 't': 'القاسم المشترك: الحوكمة تُقاس بما يحدث لا بما هو مكتوب، والتقرير يُقاس بما يغيّره لا بعدد صفحاته.'},
    ], [
        {'type': 'h', 't': 'Case one: a no-exceptions policy and a register full of exceptions'},
        {'type': 'p', 't': 'Situation: the policy requires risk committee approval for exceptions, while the register shows 22 exceptions in a year, all verbally approved by the risk manager. The auditor’s reasoning: the problem is not the number of exceptions but the missing route. Start with the highest-impact exceptions, ask for their justification, and ask whether the committee ever saw them. The finding is weak compliance with written governance, which matters more than the exception itself.'},
        {'type': 'h', 't': 'Case two: one risk appetite for the whole organisation'},
        {'type': 'p', 't': 'Situation: appetite is written as “the organisation accepts moderate risk”, while two units behave in opposite ways: one refuses any new risk, the other enters unregulated markets. The auditor’s reasoning: a general statement guides nobody. Ask for quantitative limits per category and compare actual decisions against them. The finding is that appetite exists on paper and does not work as a decision tool.'},
        {'type': 'h', 't': 'Case three: a report that says everything and nothing'},
        {'type': 'p', 't': 'Situation: the committee report runs to 40 pages with 90 risks, no prioritisation and no trend. The auditor’s reasoning: the report does not support a decision. Propose a top-ten ordering, a comparison with the prior period, and an owner and date for each response. Measure the report’s effectiveness with one question: did the committee use it in a decision that can be traced?'},
        {'type': 'note', 't': 'What they share: governance is measured by what happens rather than what is written, and a report is measured by what it changes rather than its page count.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات القسم الثاني', 'head': ['المصطلح', 'المعنى'],
         'rows': [['نبرة القمة', 'سلوك القيادة الذي يشكّل ثقافة المخاطر فعليًا'],
                  ['حدود التحمل', 'الحد الأقصى للخطر في وحدة أو منتج أو عملية'],
                  ['الخطوط الثلاثة', 'توزيع مسؤولية الخطر بين التشغيل والمخاطر والمراجعة الداخلية'],
                  ['الخطر الناشئ', 'خطر لم يستقر بعد في السجل لكنه يتحرك ويحتاج مسحًا مستمرًا'],
                  ['خريطة الحرارة', 'عرض بصري للمخاطر حسب الاحتمال والأثر'],
                  ['الاستثناء', 'قبول خطر خارج السياسة، يحتاج مسار موافقة موثقًا']]},
    ], [
        {'type': 'table', 'title': 'Section 2 terms', 'head': ['Term', 'Meaning'],
         'rows': [['Tone at the top', 'Leadership behaviour that shapes risk culture in practice'],
                  ['Tolerance limit', 'The maximum risk allowed in a unit, product or process'],
                  ['Three lines', 'The allocation of risk responsibility across operations, risk and internal audit'],
                  ['Emerging risk', 'A risk not yet settled in the register but moving, needing continuous scanning'],
                  ['Heat map', 'A visual display of risks by likelihood and impact'],
                  ['Exception', 'Accepting risk outside policy, needing a documented approval route']]},
    ]),
]

SUMMARY_AR = [
    'الإطار لغة لا قانون: COSO ERM يربط المخاطر بالاستراتيجية والأداء، وISO 31000 يعطي عملية عامة، ولا أفضلية مطلقة لأحدهما.',
    'الخطوط الثلاثة تفصل الملكية (التشغيل) عن الأطر والمراقبة (المخاطر والامتثال) عن التأكيد (المراجعة الداخلية).',
    'الحوكمة تحتاج أدوات مكتوبة: سياسة، وشهية بحدود كمية، وتفويض سلطات؛ والعبارات العامة لا تمنع شيئًا.',
    'الثقافة تُقاس بالسلوك عند الضغط وبالتناقض بين ما يُقال وما يُفعل، لا بالشعارات.',
    'الدمج يعني أن المخاطر تُقرأ قبل الأهداف وفي الموازنة ولوحة الأداء، لا في سجل منفصل.',
    'المخاطر الناشئة تحتاج مسحًا مستمرًا وسيناريوهات، وإعادة نظر في الشهية.',
    'فاعلية التقرير تُقاس بقرار يمكن تتبعه، لا بعدد الصفحات أو المخاطر.',
]
SUMMARY_EN = [
    'A framework is a language, not a law: COSO ERM links risk to strategy and performance, ISO 31000 gives a general process, and neither is absolutely preferable.',
    'The three lines separate ownership (operations) from frameworks and monitoring (risk and compliance) from assurance (internal audit).',
    'Governance needs written instruments: a policy, an appetite with quantitative limits, and delegated authority; general statements prevent nothing.',
    'Culture is measured by behaviour under pressure and by the gap between words and action, not by slogans.',
    'Integration means risks are read before objectives, in budgets and on the performance dashboard, not in a separate register.',
    'Emerging risks need continuous scanning and scenarios, and a revisit of appetite.',
    'Report effectiveness is measured by a traceable decision, not by pages or risk counts.',
]

MCQS = [
    {'ar': {'q': 'أي مما يلي يميز إطار COSO ERM 2017 عن ISO 31000؟',
            'opts': ['أنه أقدم منه', 'أنه يربط المخاطر بالاستراتيجية والأداء في خمسة مكونات و٢٠ مبدأ',
                     'أنه يخص القطاع العام فقط', 'أنه لا يحتوي عملية تقييم'],
            'a': 1, 'w': 'COSO ERM 2017 مبني على خمسة مكونات و٢٠ مبدأ ويربط المخاطر بالاستراتيجية والأداء. ISO 31000 يعطي مبادئ وإطارًا وعملية عامة، ولا يخص قطاعًا بعينه.'},
     'en': {'q': 'What distinguishes COSO ERM 2017 from ISO 31000?',
            'opts': ['It is older', 'It links risk to strategy and performance across five components and 20 principles',
                     'It applies only to the public sector', 'It contains no assessment process'],
            'a': 1, 'w': 'COSO ERM 2017 rests on five components and 20 principles and links risk to strategy and performance. ISO 31000 gives principles, a framework and a general process, and is not sector-specific.'}},

    {'ar': {'q': 'من يملك الخطر في نموذج الخطوط الثلاثة؟',
            'opts': ['الخط الأول: التشغيل', 'الخط الثاني: إدارة المخاطر', 'الخط الثالث: المراجعة الداخلية', 'لجنة المراجعة'],
            'a': 0, 'w': 'الخط الأول يملك الخطر لأنه يخلقه ويديره يوميًا. الخط الثاني يضع الأطر ويراقب، والثالث يؤكّد، واللجنة تشرف ولا تملك الخطر التشغيلي.'},
     'en': {'q': 'Who owns the risk under the Three Lines Model?',
            'opts': ['The first line: operations', 'The second line: risk management', 'The third line: internal audit', 'The audit committee'],
            'a': 0, 'w': 'The first line owns the risk because it creates and manages it daily. The second line sets frameworks and monitors, the third assures, and the committee oversees without owning operating risk.'}},

    {'ar': {'q': 'شهية مخاطر مكتوبة بأن المؤسسة «تتحمل مخاطر متوسطة». ما الحكم؟',
            'opts': ['كافية لأنها معتمدة من المجلس', 'غير قابلة للقياس فلا توجّه قرارًا، وتحتاج حدودًا لكل فئة',
                     'تُلغى لأن الشهية غير ضرورية', 'تُترك كما هي ويُقاس الالتزام بالانطباع'],
            'a': 1, 'w': 'العبارة العامة لا تُثبت التزامًا ولا تجاوزًا. الشهية تُكتب لكل فئة بحدود كمية حتى تصبح أداة قرار قابلة للاختبار.'},
     'en': {'q': 'Appetite is written as “the organisation accepts moderate risk”. How do you judge it?',
            'opts': ['Adequate because the board approved it', 'Unmeasurable, so it guides no decision, and needs limits per category',
                     'Abolished because appetite is unnecessary', 'Left as is with compliance judged by impression'],
            'a': 1, 'w': 'A general statement proves neither compliance nor breach. Appetite is written per category with quantitative limits so it becomes a testable decision tool.'}},

    {'ar': {'q': '٢٢ استثناءً بموافقة شفهية من مدير المخاطر بينما السياسة تشترط موافقة اللجنة. أخطر ما في الأمر:',
            'opts': ['عدد الاستثناءات', 'غياب مسار الموافقة الموثق وعدم عرضها على اللجنة',
                     'أن الاستثناءات شفهية فقط', 'أن مدير المخاطر مشغول'],
            'a': 1, 'w': 'الخطر الحقيقي تجاوز الحوكمة المكتوبة: استثناءات خارج المسار وحرمان اللجنة من قرارها. العدد والشفهية أعراض، والمسار هو الجذر.'},
     'en': {'q': '22 exceptions were verbally approved by the risk manager while policy requires committee approval. The most serious issue:',
            'opts': ['The number of exceptions', 'The missing documented approval route and the committee never seeing them',
                     'That the exceptions were only verbal', 'That the risk manager was busy'],
            'a': 1, 'w': 'The real risk is bypassing written governance: exceptions outside the route and the committee denied its decision. Count and verbal form are symptoms; the route is the root.'}},

    {'ar': {'q': 'أي مما يلي دليل قوي على ضعف ثقافة المخاطر؟',
            'opts': ['وجود سياسة مخاطر حديثة', 'تناقض بين سياسة «لا استثناءات» وسجل استثناءات شهري',
                     'عدد وحدات المؤسسة', 'استخدام أداة إدارة مخاطر معروفة'],
            'a': 1, 'w': 'الثقافة تُقاس بالتناقض بين القول والفعل. السياسة الحديثة والأداة المعروفة لا تقول شيئًا عن السلوك الفعلي.'},
     'en': {'q': 'Which is strong evidence of a weak risk culture?',
            'opts': ['A recently updated risk policy', 'A contradiction between a “no exceptions” policy and a monthly exceptions log',
                     'The number of business units', 'The use of a well-known risk tool'],
            'a': 1, 'w': 'Culture is measured by the gap between words and action. A modern policy and a known tool say nothing about actual behaviour.'}},

    {'ar': {'q': 'متى تبدأ إدارة المخاطر في المؤسسة؟',
            'opts': ['بعد إقرار الموازنة', 'عند وضع الأهداف والاستراتيجية', 'بعد أول خسارة كبيرة', 'عند تعيين مدير مخاطر'],
            'a': 1, 'w': 'المخاطر تُقرأ قبل الأهداف لأنها تهدد تحقيقها؛ الدمج يبدأ في لحظة اختيار البديل الاستراتيجي.'},
     'en': {'q': 'When does risk management begin in an organisation?',
            'opts': ['After the budget is approved', 'At objective and strategy setting', 'After the first major loss', 'When a risk manager is hired'],
            'a': 1, 'w': 'Risks are read before objectives because they threaten their achievement; integration starts at the moment a strategic option is chosen.'}},

    {'ar': {'q': 'أي عنصر لا يلزم أن يحمله تقرير المخاطر للجنة؟',
            'opts': ['ترتيب الأولوية', 'اتجاه الخطر مقارنة بالفترة السابقة', 'مسؤول وتاريخ لكل استجابة',
                     'قائمة كل المخاطر بلا استثناء'],
            'a': 3, 'w': 'القائمة الكاملة بلا ترتيب تُغرق اللجنة ولا تدعم قرارًا. المطلوب أهم المخاطر واتجاهها ومسؤول الاستجابة وتاريخها.'},
     'en': {'q': 'Which element need not be in a risk report to the committee?',
            'opts': ['Prioritisation', 'The risk’s trend against the prior period', 'An owner and date for each response',
                     'An exhaustive list of every risk'],
            'a': 3, 'w': 'An unranked full list drowns the committee and supports no decision. What is needed is the key risks, their direction, and an owner and date for each response.'}},

    {'ar': {'q': 'المخاطر الناشئة تُدار أساسًا بـ:',
            'opts': ['إضافتها للسجل بعد أن تتحقق', 'مسح بيئي مستمر وسيناريوهات ومراجعة الشهية',
                     'انتظار تقرير المراجع الخارجي', 'تأجيلها إلى السنة المالية القادمة'],
            'a': 1, 'w': 'الناشئ لم يظهر بعد في السجل، فطريقته المسح المستمر والسيناريوهات وإعادة النظر في الشهية، لا الانتظار حتى التحقق.'},
     'en': {'q': 'Emerging risks are mainly managed by:',
            'opts': ['Adding them to the register once they materialise', 'Continuous environmental scanning, scenarios and revisiting appetite',
                     'Waiting for the external auditor’s report', 'Deferring them to the next financial year'],
            'a': 1, 'w': 'An emerging risk is not yet in the register, so the method is continuous scanning, scenarios and revisiting appetite, not waiting for it to materialise.'}},

    {'ar': {'q': 'وظيفة الامتثال بدأت تؤكّد على فاعلية الضوابط التي صمّمتها. المشكلة:',
            'opts': ['لا مشكلة، فهي تعرف الضوابط أكثر', 'مراجعة ذاتية تُفقد التأكيد معناه وتحتاج فصلًا بين التصميم والتأكيد',
                     'المشكلة في الميزانية', 'المشكلة في نقص الأدلة فقط'],
            'a': 1, 'w': 'من يصمّم ثم يؤكّد يحكم على عمله، وهو تهديد المراجعة الذاتية. الحل فصل التأكيد أو إفصاح وتقييد قوة الرأي.'},
     'en': {'q': 'The compliance function has begun assuring the effectiveness of controls it designed. The problem is:',
            'opts': ['None, it knows the controls best', 'Self-review that empties assurance of meaning and needs separation of design from assurance',
                     'A budget issue', 'Only a lack of evidence'],
            'a': 1, 'w': 'Designing and then assuring is judging your own work, a self-review threat. The answer is separating assurance or disclosing and limiting the opinion.'}},

    {'ar': {'q': 'أي أداة تجيب عن سؤال «من يستطيع قبول خطر أو الموافقة على استثناء»؟',
            'opts': ['خريطة الحرارة', 'تفويض السلطات', 'سجل المخاطر', 'خطة الاستمرارية'],
            'a': 1, 'w': 'تفويض السلطات يحدد من يملك قرار قبول الخطر والاستثناء. خريطة الحرارة تعرض، والسجل يسجّل، وخطة الاستمرارية تستجيب.'},
     'en': {'q': 'Which instrument answers “who may accept a risk or approve an exception”?',
            'opts': ['The heat map', 'Delegated authority', 'The risk register', 'The continuity plan'],
            'a': 1, 'w': 'Delegated authority sets who owns the decision to accept risk and grant exceptions. The heat map displays, the register records, and the continuity plan responds.'}},

    {'ar': {'q': 'لجنة المخاطر تريد تقريرًا يساعدها على قرار. الأنسب:',
            'opts': ['كل المخاطر بتفصيل كامل', 'أهم المخاطر مع اتجاهها واستجابتها ومسؤولها وتاريخها',
                     'ملخص شفهي في الاجتماع', 'قائمة الاستثناءات فقط'],
            'a': 1, 'w': 'القرار يحتاج ترتيبًا واتجاهًا ومسؤولية ومواعيد. التفصيل الكامل والملخص الشفهي وقائمة الاستثناءات وحدها لا تصنع قرارًا.'},
     'en': {'q': 'The risk committee wants a report that supports a decision. Best form:',
            'opts': ['Every risk in full detail', 'Key risks with their trend, response, owner and date',
                     'A verbal summary in the meeting', 'The exceptions list only'],
            'a': 1, 'w': 'A decision needs prioritisation, direction, accountability and dates. Full detail, a verbal summary, or exceptions alone do not make one.'}},

    {'ar': {'q': 'الحوكمة السليمة تتطلب أن تكون تقارير الخط الثاني إلى:',
            'opts': ['مدير المخاطر نفسه فقط', 'جهة مستقلة عن التشغيل وتصل إلى اللجنة',
                     'المراجع الخارجي', 'إدارة الموارد البشرية'],
            'a': 1, 'w': 'الخط الثاني يحتاج مسارًا مستقلًا عن التشغيل يصل إلى اللجنة، وإلا صار تقريره رهينة من يراقبه.'},
     'en': {'q': 'Sound governance requires second-line reporting to:',
            'opts': ['The risk manager alone', 'A party independent of operations with access to the committee',
                     'The external auditor', 'Human resources'],
            'a': 1, 'w': 'The second line needs a route independent of operations that reaches the committee; otherwise its reporting is hostage to those it monitors.'}},
]
