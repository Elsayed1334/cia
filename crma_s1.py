# -*- coding: utf-8 -*-
"""القسم الأول من CRMA: أدوار المراجعة الداخلية ومسؤولياتها (٢٠٪)."""

SUB_AR = ('دور المراجعة الداخلية في تأكيد المخاطر: متى تأكّد ومتى تستشير، والكفاءات التي تحتاجها، '
          'واستقلالها وكيف يُقاس ويُبلَّغ عن الإضرار به، ثم تنسيق جهود التأكيد والاعتماد على الآخرين '
          'وبناء خريطة التأكيد المؤسسية.')
SUB_EN = ('The internal audit role in risk assurance: when it assures and when it consults, the competencies it needs, '
          'its independence and how that is judged and reported when impaired, then coordinating assurance efforts, '
          'relying on others, and building the organisation-wide assurance map.')

TREE_AR = [
    {'t': 'أدوار المراجعة الداخلية وكفاءاتها', 'kids': [
        {'t': 'التأكيد أم الاستشارة', 'kids': ['تأكيد: تقييم مستقل يرفع الثقة', 'استشارة: تحسين وتقديم مشورة دون تولّي الإدارة', 'الخط الأحمر: لا تتخذ قرارًا إداريًا نيابة عن الإدارة']},
        {'t': 'الكفاءات', 'kids': ['معرفة بالمخاطر والأطر', 'خبرة عملية موثقة', 'موارد كافية أو شراء الخدمة', 'تدريب مستمر']},
        {'t': 'الاستقلال والموضوعية', 'kids': ['التبعية التنظيمية للجنة المراجعة', 'تقييم سنوي للاستقلال', 'الإبلاغ عن الإضرار بالأطراف المناسبة']},
    ]},
    {'t': 'التنسيق', 'kids': [
        {'t': 'استراتيجية إدارة المخاطر المؤسسية', 'kids': ['الاقتراح أو المساهمة في التحسين', 'دون تولّي ملكية المخاطر']},
        {'t': 'الاعتماد على عمل الآخرين', 'kids': ['داخلي: امتثال، جودة، مخاطر', 'خارجي: مراجع خارجي، جهات رقابية', 'شروط الاعتماد: كفاءة، موضوعية، منهج، أدلة']},
        {'t': 'خريطة التأكيد', 'kids': ['من يغطي أي خطر', 'الفجوات والتكرار', 'تحديثها مع تغيّر المخاطر']},
    ]},
]

TREE_EN = [
    {'t': 'Internal audit roles and competencies', 'kids': [
        {'t': 'Assurance or consulting', 'kids': ['Assurance: an independent evaluation that raises confidence', 'Consulting: improvement and advice without taking over management', 'Red line: never make a management decision on management’s behalf']},
        {'t': 'Competencies', 'kids': ['Knowledge of risks and frameworks', 'Documented practical experience', 'Sufficient resources or bought-in service', 'Continuing development']},
        {'t': 'Independence and objectivity', 'kids': ['Reporting line to the audit committee', 'Annual independence assessment', 'Reporting impairment to the appropriate parties']},
    ]},
    {'t': 'Coordination', 'kids': [
        {'t': 'Organisation-wide risk management strategy', 'kids': ['Recommend it or contribute to improving it', 'Without taking ownership of risks']},
        {'t': 'Relying on the work of others', 'kids': ['Internal: compliance, quality, risk', 'External: external auditor, regulator', 'Conditions: competency, objectivity, method, evidence']},
        {'t': 'Assurance map', 'kids': ['Who covers which risk', 'Gaps and duplication', 'Updated as risks change']},
    ]},
]

SECTIONS = [
    ('مكان CRMA: ماذا يعني «تأكيد إدارة المخاطر»', 'Where CRMA sits: what risk management assurance means', [
        {'type': 'p', 't': 'إدارة المخاطر ليست ورقة تُكتب مرة في السنة؛ هي عملية تبدأ بتحديد المخاطر، ثم تقييمها، ثم اختيار استجابة، ثم متابعة ما يحدث فعلًا. وتأكيد إدارة المخاطر هو أن يأتي طرف مستقل فيسأل سؤالًا واحدًا: هل هذه العملية تعمل كما تقول الإدارة؟ ليس هل القرار صحيح، بل هل المنظومة التي اتُّخذ بها القرار سليمة ومطبَّقة.'},
        {'type': 'p', 't': 'هذا هو الفرق بين المراجع وبين مدير المخاطر. مدير المخاطر يملك العملية ويشغّلها، والمراجع يقيسها ويحكم عليها. ولو شغّلها المراجع بنفسه فقد حكم على عمله، وسقط التأكيد.'},
        {'type': 'h', 't': 'ثلاثة أسئلة يقيسها التأكيد'},
        {'type': 'ol', 'items': [
            'هل المخاطر التي تهم المؤسسة كلها موجودة في السجل، أم أن السجل يغطي ما يسهل قياسه فقط؟',
            'هل التقييم معقول: الاحتمال والأثر مبنيان على أساس، أم أرقام تُكرَّر من سنة لسنة؟',
            'هل الاستجابة نُفِّذت فعلًا، أم أن الخطة مكتوبة والتنفيذ متوقف؟']},
        {'type': 'note', 't': 'قاعدة عملية: التأكيد لا يبدأ من السجل، بل من المخاطر نفسها. تقرأ السجل بعد أن تكون كوّنت رأيك فيما يمكن أن يضر المؤسسة.'},
    ], [
        {'type': 'p', 't': 'Risk management is not a document written once a year; it is a process that identifies risks, assesses them, chooses a response, and then watches what actually happens. Risk management assurance is an independent party asking one question: does that process work the way management says it does? Not whether the decision was right, but whether the system behind the decision is sound and applied.'},
        {'type': 'p', 't': 'That is the difference between an auditor and a risk manager. The risk manager owns and runs the process; the auditor measures it and judges it. If the auditor runs it, they are judging their own work, and the assurance is gone.'},
        {'type': 'h', 't': 'Three questions assurance tests'},
        {'type': 'ol', 'items': [
            'Are the risks that matter to the whole organisation in the register, or does the register hold only what is easy to measure?',
            'Is the assessment reasonable: are likelihood and impact based on something, or are the numbers copied from year to year?',
            'Was the response actually implemented, or is the plan written and the execution stalled?']},
        {'type': 'note', 't': 'Working rule: assurance does not start from the register, but from the risks themselves. Read the register after you have formed a view of what can hurt the organisation.'},
    ]),

    ('الدوران: التأكيد والاستشارة', 'The two roles: assurance and consulting', [
        {'type': 'p', 't': 'المراجعة الداخلية تقدّم خدمتين. التأكيد: تقييم موضوعي مستقل يرفع ثقة الأطراف المعنية. والاستشارة: مشورة وتحسين، بطبيعتها استشارية وتضيف قيمة لكنها لا تُغني عن التأكيد. والاثنتان مسموحتان بشرط ألا يتحول المراجع إلى منفّذ.'},
        {'type': 'table', 'title': 'الفرق في الممارسة', 'head': ['الوجه', 'تأكيد', 'استشارة'],
         'rows': [['السؤال', 'هل ما تقوله الإدارة صحيح؟', 'كيف نحسّن هذا؟'],
                  ['المخرَج', 'رأي وحكم', 'مشورة واقتراح'],
                  ['ملكية القرار', 'الإدارة', 'الإدارة'],
                  ['الخطر على الموضوعية', 'منخفض إذا بقي بعيدًا', 'مرتفع إذا صمّم ثم راجع']]},
        {'type': 'h', 't': 'الخط الأحمر'},
        {'type': 'p', 't': 'لو صمّمت الإدارةُ إطارَ المخاطر بناءً على استشارتك، ثم راجعته بعد سنة وقلت إنه فعّال، فأنت تراجع تصميمك. الحل ليس الامتناع عن الاستشارة، بل الإفصاح: يذكر التقرير أن المراجع شارك في التصميم، وأن رأيه في هذا الجزء أقل قوة، وأن التأكيد النهائي يحتاج مراجعة من طرف آخر أو سنة إضافية من التطبيق.'},
        {'type': 'note', 't': 'متى ترفض المهمة الاستشارية؟ إذا كانت ستتخذ قرارًا إداريًا، أو ستشرف على تنفيذ، أو ستجعل المراجع مسؤولًا عن نتيجة يحكم عليها لاحقًا.'},
    ], [
        {'type': 'p', 't': 'Internal audit provides two services. Assurance: an independent, objective evaluation that raises the confidence of stakeholders. Consulting: advice and improvement, advisory in nature, adding value but never a substitute for assurance. Both are allowed, provided the auditor does not become the executor.'},
        {'type': 'table', 'title': 'The difference in practice', 'head': ['Face', 'Assurance', 'Consulting'],
         'rows': [['The question', 'Is what management says true?', 'How do we improve this?'],
                  ['Output', 'An opinion and a judgement', 'Advice and a recommendation'],
                  ['Who owns the decision', 'Management', 'Management'],
                  ['Threat to objectivity', 'Low if kept at a distance', 'High if you design it and then audit it']]},
        {'type': 'h', 't': 'The red line'},
        {'type': 'p', 't': 'If management built its risk framework on your advice, and a year later you audit it and call it effective, you are auditing your own design. The answer is not to refuse consulting but to disclose: the report states that the auditor took part in the design, that the opinion on that part is weaker, and that final assurance needs another party or another year of operation.'},
        {'type': 'note', 't': 'When do you decline a consulting engagement? When it would make a management decision, supervise implementation, or make the auditor accountable for an outcome they will later judge.'},
    ]),

    ('الكفاءات: ما تحتاجه وظيفة التأكيد', 'Competencies: what an assurance function needs', [
        {'type': 'p', 't': 'القسم الأول من المنهج يطلب أن تحدد الوظيفة الخدمات المناسبة لتأكيد المخاطر، ثم تحدد المعرفة والمهارات والكفاءات اللازمة لتقديمها، سواء بُنيت داخليًا أو اشتُريت من الخارج.'},
        {'type': 'table', 'title': 'الكفاءات الأربع', 'head': ['الكفاءة', 'معناها في تأكيد المخاطر'],
         'rows': [['معرفة الأطر', 'تفهم COSO ERM وISO 31000 والأطر الرقابية وتقارن بينها دون تقديس واحد'],
                  ['مهارة القياس', 'تقرأ سجل المخاطر وتختبر معقولية الأرقام وتستخدم تحليلات البيانات'],
                  ['الحكم المهني', 'تفرّق بين خطر مقبول بخبرة وخطر مُهمَل، وتقولها بوضوح'],
                  ['التواصل', 'تكتب للإدارة واللجنة بلغة القرار لا بلغة المراجعة']]},
        {'type': 'h', 't': 'عندما لا تملك الكفاءة'},
        {'type': 'ul', 'items': [
            'الشراء من الخارج: مقاول أو خبير، بشرط أن يبقى الحكم في يد الوظيفة وأن تُراجع جودة العمل.',
            'الشراكة المؤقتة: مراجع من قسم آخر يشارك بخبرة متخصصة.',
            'التدريب المخطط: لا تعتمد على شهادة فرد واحد؛ الكفاءة تكون في الوظيفة لا في الشخص.']},
        {'type': 'note', 't': 'سؤال متكرر في الامتحان: إذا كانت الوظيفة لا تملك الكفاءة الكافية لمهمة تأكيد، فالجواب ليس تنفيذها بأقل جودة، بل الحصول على الكفاءة أو الإبلاغ عن القيد.'},
    ], [
        {'type': 'p', 't': 'The first section of the syllabus asks the function to determine the services appropriate for risk assurance, then to determine the knowledge, skills and competencies needed to deliver them, whether developed internally or procured.'},
        {'type': 'table', 'title': 'The four competencies', 'head': ['Competency', 'What it means in risk assurance'],
         'rows': [['Framework knowledge', 'You understand COSO ERM, ISO 31000 and control frameworks and compare them without worshipping one'],
                  ['Measurement skill', 'You read a risk register, test whether the numbers are reasonable, and use data analytics'],
                  ['Professional judgement', 'You separate a risk accepted on evidence from a risk ignored, and say so plainly'],
                  ['Communication', 'You write to management and the board in the language of decisions, not of audit']]},
        {'type': 'h', 't': 'When the competency is missing'},
        {'type': 'ul', 'items': [
            'Buy it: a contractor or specialist, provided the judgement stays with the function and the work is quality-reviewed.',
            'Borrow it: an auditor from another unit contributing specialist knowledge.',
            'Develop it: planned training, and never resting on one individual’s certificate; competency belongs to the function, not the person.']},
        {'type': 'note', 't': 'A recurring exam question: if the function lacks the competency for an assurance engagement, the answer is not to do it poorly but to obtain the competency or report the limitation.'},
    ]),

    ('الاستقلال والموضوعية', 'Independence and objectivity', [
        {'type': 'p', 't': 'الاستقلال حالة الوظيفة: أين تجلس في الهيكل، ولمن ترفع، وهل ميزانيتها وجدولها بيدها. والموضوعية حالة الفرد: هل يخضع رأيه لتأثير أو مصلحة أو ضغط. الاستقلال شرط للموضوعية، ولا يكفي وحده.'},
        {'type': 'ul', 'items': [
            'التبعية: ترفع وظيفة المراجعة إلى لجنة المراجعة أو ما يعادلها، لا إلى مدير تنفيذي تراجعه.',
            'التقييم السنوي: تقيّم الوظيفة استقلالها وتوثّق التهديدات (مصلحة شخصية، مراجعة ذاتية، علاقة، ضغط) والإجراءات المتخذة.',
            'الإبلاغ عن الإضرار: إذا تأثر الاستقلال أو الموضوعية، يُبلَّغ عنه للأطراف المناسبة، ويكون الإبلاغ مكتوبًا وموثقًا.']},
        {'type': 'h', 't': 'أمثلة إضرار حقيقية'},
        {'type': 'table', 'title': 'التهديد وما يفعله المراجع', 'head': ['الحالة', 'الاستجابة'],
         'rows': [['المراجع يملك أسهمًا في شركة يراودها', 'إفصاح وتنحٍّ عن المهمة'],
                  ['راجع نظامًا صمّمه قبل سنتين', 'إفصاح وتقييد قوة الرأي أو إسناد المهمة لغيره'],
                  ['مدير مالي يضغط على نطاق العمل', 'تصعيد للجنة المراجعة وتوثيق المحاولة'],
                  ['مراجع انتقل من إدارة المخاطر قبل أشهر', 'فترة تبريد ومهام لا تمسّ عمله السابق']]},
        {'type': 'note', 't': 'الاستقلال لا يعني القطيعة؛ المراجع يحتاج الوصول إلى الإدارة يوميًا. المطلوب ألا تكون العلاقة سببًا في تغيير الرأي.'},
    ], [
        {'type': 'p', 't': 'Independence is a state of the function: where it sits in the structure, to whom it reports, and whether it controls its budget and plan. Objectivity is a state of the individual: whether their judgement is bent by an interest, a relationship or pressure. Independence is a condition for objectivity, and never enough on its own.'},
        {'type': 'ul', 'items': [
            'Reporting line: the audit function reports to the audit committee or its equivalent, not to an executive it audits.',
            'Annual assessment: the function assesses its independence and documents the threats (self-interest, self-review, relationship, pressure) and the safeguards applied.',
            'Reporting impairment: where independence or objectivity is impaired, it is reported to the appropriate parties, in writing and on record.']},
        {'type': 'h', 't': 'Real impairment cases'},
        {'type': 'table', 'title': 'The situation and what the auditor does', 'head': ['Situation', 'Response'],
         'rows': [['The auditor holds shares in a company they audit', 'Disclose and withdraw from the engagement'],
                  ['Auditing a system they designed two years ago', 'Disclose and limit the strength of the opinion, or hand the engagement to someone else'],
                  ['A finance director pressures the scope', 'Escalate to the audit committee and document the attempt'],
                  ['An auditor joined from risk management months ago', 'Cooling-off period, and no engagements touching their former work']]},
        {'type': 'note', 't': 'Independence does not mean distance; the auditor needs daily access to management. What is required is that the relationship never changes the opinion.'},
    ]),

    ('تنسيق جهود التأكيد والاعتماد على الآخرين', 'Coordinating assurance and relying on others', [
        {'type': 'p', 't': 'في المؤسسة أكثر من جهة تؤكّد: المراجعة الداخلية، وإدارة المخاطر، والامتثال، وضمان الجودة، والمراجع الخارجي، والجهة الرقابية. لو عملت كلها منفصلة، تكرر الجهد وتترك فجوات. والمنهج يطلب من المراجع أن ينسّق، وأن يحدد هل يعتمد على عمل غيره.'},
        {'type': 'h', 't': 'شروط الاعتماد على عمل طرف آخر'},
        {'type': 'ol', 'items': [
            'الكفاءة: هل الفريق مؤهل للموضوع وله سجل موثوق؟',
            'الموضوعية: هل هو مستقل عن النشاط الذي يؤكّد عليه؟',
            'المنهج: هل عمله مبني على معايير مقبولة وخطة موثقة؟',
            'الأدلة: هل يمكنك الوصول إلى أوراقه واختبار عينة منها بنفسك؟']},
        {'type': 'p', 't': 'إن اختل شرط منها، لا تعتمد؛ استخدم عمله كمؤشر واختبره، أو نفّذ العمل بنفسك. والاعتماد ليس شيكًا مفتوحًا: يُوثَّق نطاقه وحدوده، ويُعاد تقييمه في كل دورة.'},
        {'type': 'note', 't': 'خطأ شائع: الاعتماد على تقرير طرف آخر دون قراءة منهجه. التقرير النهائي الجيد يذكر ما اعتمد عليه وما اختبره بنفسه.'},
    ], [
        {'type': 'p', 't': 'More than one party assures in an organisation: internal audit, risk management, compliance, quality assurance, the external auditor, and the regulator. Working in isolation, they duplicate effort and leave gaps. The syllabus asks the auditor to coordinate, and to determine whether to rely on the work of others.'},
        {'type': 'h', 't': 'Conditions for relying on another party’s work'},
        {'type': 'ol', 'items': [
            'Competency: is the team qualified for the subject and does it have a credible record?',
            'Objectivity: is it independent of the activity it assures?',
            'Method: is its work based on accepted standards and a documented plan?',
            'Evidence: can you reach its working papers and test a sample yourself?']},
        {'type': 'p', 't': 'If any condition fails, do not rely; use the work as an indicator and test it, or do the work yourself. Reliance is not an open cheque: its scope and limits are documented and reassessed each cycle.'},
        {'type': 'note', 't': 'A common error: relying on another party’s report without reading the method. A sound final report states what was relied on and what was tested directly.'},
    ]),

    ('خريطة التأكيد المؤسسية', 'The organisation-wide assurance map', [
        {'type': 'p', 't': 'خريطة التأكيد جدول بسيط في شكله، ثقيل في معناه: على جانب المخاطر الرئيسية، وعلى الجانب الآخر من يؤكّد عليها (داخليًا وخارجيًا)، وبأي قوة. الغرض منها أن ترى بعينك أين التغطية ثلاثية وأين لا يوجد أحد.'},
        {'type': 'table', 'title': 'شكل الخريطة', 'head': ['الخطر', 'من يؤكّد', 'قوة التأكيد', 'الفجوة'],
         'rows': [['أمن المعلومات', 'أمن المعلومات + مراجع خارجي', 'قوي', 'لا يوجد'],
                  ['سلسلة التوريد', 'الامتثال فقط', 'متوسط', 'لا تأكيد مستقل'],
                  ['الاستمرارية', 'لا أحد', 'لا يوجد', 'فجوة كاملة'],
                  ['الاحتيال المالي', 'المراجعة الداخلية', 'قوي', 'لا يوجد']]},
        {'type': 'h', 't': 'كيف تستخدمها'},
        {'type': 'ul', 'items': [
            'تحديثها كل دورة مخاطر، لأن المخاطر تتحرك والخريطة القديمة تطمئن زورًا.',
            'استخدامها في تخطيط المراجعة: الفجوة أولى بالمهمة من المنطقة المغطاة ثلاث مرات.',
            'عرضها على لجنة المراجعة: صورة واحدة تجيب عن سؤال «هل نحن مغطّون؟».']},
        {'type': 'note', 't': 'الخريطة ليست تقريرًا للاستهلاك؛ إن لم تغيّر خطة المراجعة فهي تمرين شكلي.'},
    ], [
        {'type': 'p', 't': 'The assurance map is simple in form and heavy in meaning: key risks on one side, and who assures them (internally and externally) on the other, with how strong that assurance is. Its purpose is to let you see where coverage is tripled and where nobody is looking.'},
        {'type': 'table', 'title': 'The shape of the map', 'head': ['Risk', 'Who assures', 'Assurance strength', 'Gap'],
         'rows': [['Information security', 'Security function + external auditor', 'Strong', 'None'],
                  ['Supply chain', 'Compliance only', 'Moderate', 'No independent assurance'],
                  ['Business continuity', 'Nobody', 'None', 'Full gap'],
                  ['Financial fraud', 'Internal audit', 'Strong', 'None']]},
        {'type': 'h', 't': 'How to use it'},
        {'type': 'ul', 'items': [
            'Refresh it every risk cycle, because risks move and a stale map gives false comfort.',
            'Use it in audit planning: a gap deserves an engagement before an area covered three times over.',
            'Show it to the audit committee: one picture answers “are we covered?”.']},
        {'type': 'note', 't': 'The map is not a report for consumption; if it does not change the audit plan, it was a formality.'},
    ]),

    ('المساهمة في استراتيجية إدارة المخاطر', 'Contributing to the risk management strategy', [
        {'type': 'p', 't': 'المنهج يطلب أن يوصي المراجع بإنشاء استراتيجية وعمليات لإدارة المخاطر على مستوى المؤسسة، أو أن يساهم في تحسين القائم منها. والفرق بين الاثنين هو الفرق بين أن تبني وأن تحسّن؛ وكلاهما مسموح بشرط ألا يصبح المراجع مالكًا للعملية.'},
        {'type': 'table', 'title': 'مساهمة مشروعة وأخرى تتجاوز الحد', 'head': ['مشروع', 'متجاوز'],
         'rows': [['مراجعة مسودة سياسة المخاطر وإبداء ملاحظات', 'كتابة السياسة واعتمادها'],
                  ['اقتراح إطار ومنهجية تقييم', 'تشغيل التقييم وإصدار نتائجه'],
                  ['تدريب الإدارة على مفاهيم المخاطر', 'تحديد شهية المخاطر بدل الإدارة'],
                  ['تقييم نضج إدارة المخاطر', 'إدارة سجل المخاطر نيابة عن مدير المخاطر']]},
        {'type': 'p', 't': 'لو طُلب منك أن تتولى ما هو في العمود الثاني، فالجواب المهني: نعم نساعد، لكن الملكية والقرار للإدارة، ونحن نؤكّد لاحقًا بشكل مستقل. وتُوثَّق هذه الحدود في ميثاق المراجعة قبل البدء لا بعده.'},
        {'type': 'note', 't': 'الامتحان يحب هذه النقطة: «ماذا يفعل المراجع إذا طلبت منه الإدارة إدارة المخاطر؟» الجواب: يوضّح تعارض الأدوار ويحصل على قرار مكتوب من اللجنة، ولا يقبل الملكية.'},
    ], [
        {'type': 'p', 't': 'The syllabus asks the auditor to recommend establishing an organisation-wide risk management strategy and processes, or to contribute to improving what exists. The difference between the two is the difference between building and improving; both are allowed provided the auditor does not become the process owner.'},
        {'type': 'table', 'title': 'Legitimate contribution and what crosses the line', 'head': ['Legitimate', 'Crosses the line'],
         'rows': [['Reviewing a draft risk policy and commenting', 'Writing the policy and approving it'],
                  ['Proposing a framework and assessment methodology', 'Running the assessment and issuing its results'],
                  ['Training management in risk concepts', 'Setting risk appetite in management’s place'],
                  ['Assessing the maturity of risk management', 'Managing the risk register for the risk manager']]},
        {'type': 'p', 't': 'If you are asked to take on the second column, the professional answer is: yes, we help, but ownership and decision sit with management, and we will assure it independently later. Those boundaries are written into the audit charter before the work starts, not after.'},
        {'type': 'note', 't': 'Exams like this point: what does the auditor do when management asks them to run risk management? Explain the role conflict, obtain a written decision from the committee, and do not accept ownership.'},
    ]),

    ('حالات عملية بعين المراجع', 'Practice cases through the auditor’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: سجل مخاطر نظيف جدًا'},
        {'type': 'p', 't': 'الوضع: سجل المخاطر يعرض ١٤ خطرًا كلها «منخفضة»، والشركة دخلت سوقين جديدين في نفس السنة ولم يظهر أي منهما في السجل. تفكير المراجع: النظافة ليست دليلًا على السلامة؛ قد تكون دليلًا على ضعف التحديد. يبدأ من التغييرات الاستراتيجية (أسواق، منتجات، أنظمة، أشخاص) ويسأل: أي خطر نتج عن كل تغيير؟ ثم يقارن بما في السجل. النتيجة عادة فجوة في التحديد لا في التقييم.'},
        {'type': 'h', 't': 'الحالة الثانية: مدير يريد أن يشاركك في الكتابة'},
        {'type': 'p', 't': 'الوضع: مدير المخاطر يطلب أن يكتب فريق المراجعة فقرات التقييم في تقريره السنوي. تفكير المراجع: هذا انتقال من التأكيد إلى العمل. الرفض المهني ليس رفضًا للتعاون؛ العرض البديل: نراجع منهجيتك ونبدي ملاحظات موثقة، ويبقى التقرير باسم الإدارة. ولو أصرّ، يُرفع الأمر إلى اللجنة لأنه مساس بموضوعية الوظيفة.'},
        {'type': 'h', 't': 'الحالة الثالثة: اعتماد على تقرير امتثال'},
        {'type': 'p', 't': 'الوضع: إدارة الامتثال أصدرت تقريرًا يقول إن جميع المخاطر التنظيمية مغطاة، والمراجع يريد الاعتماد عليه لتوفير الوقت. تفكير المراجع: يقرأ المنهج أولًا، يختبر عينة، يسأل من راجع عمل الامتثال ومن أي جهة ترفع. إن كان التقرير داخليًا بلا مراجعة مستقلة، فهو مؤشر لا دليل؛ يستخدمه في التخطيط ويختبر أهم بنوده بنفسه، ويذكر ذلك في التقرير.'},
        {'type': 'note', 't': 'القاسم المشترك في الحالات الثلاث: المراجع لا يقبل صورة جاهزة، ويسأل دائمًا «من أنتج هذا، ومن راجعه، وما الدليل؟».'},
    ], [
        {'type': 'h', 't': 'Case one: a very clean risk register'},
        {'type': 'p', 't': 'Situation: the register shows 14 risks, all “low”, while the company entered two new markets that year and neither appears. The auditor’s reasoning: cleanliness is not evidence of safety; it may be evidence of weak identification. Start from strategic change (markets, products, systems, people) and ask what risk each change created, then compare with the register. The finding is usually a gap in identification, not in assessment.'},
        {'type': 'h', 't': 'Case two: a manager who wants you to co-write'},
        {'type': 'p', 't': 'Situation: the risk manager asks the audit team to write the assessment paragraphs of its annual report. The auditor’s reasoning: that crosses from assurance into execution. Declining is not refusing to help; the alternative offered is: we review your methodology and give documented comments, and the report stays management’s. If the request persists, it goes to the committee because the function’s objectivity is at stake.'},
        {'type': 'h', 't': 'Case three: relying on a compliance report'},
        {'type': 'p', 't': 'Situation: compliance issued a report saying all regulatory risks are covered, and the auditor wants to rely on it to save time. The auditor’s reasoning: read the method first, test a sample, ask who reviewed compliance’s work and to whom it reports. If the report is internal with no independent review, it is an indicator, not evidence; use it in planning, test the most material items directly, and say so in the report.'},
        {'type': 'note', 't': 'What the three cases share: the auditor never accepts a ready-made picture, and always asks who produced this, who reviewed it, and what is the evidence?'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات القسم الأول', 'head': ['المصطلح', 'المعنى'],
         'rows': [['تأكيد المخاطر', 'تقييم مستقل لمدى فاعلية إدارة المخاطر في المؤسسة'],
                  ['خريطة التأكيد', 'جدول يربط المخاطر الرئيسية بجهات التأكيد وقوة كل تأكيد'],
                  ['الاعتماد على عمل الآخرين', 'قبول عمل طرف آخر كدليل بعد تقييم كفاءته وموضوعيته ومنهجه'],
                  ['الإضرار بالاستقلال', 'حالة تضعف فيها موضوعية الوظيفة أو الفرد، وتُبلَّغ وتُوثَّق'],
                  ['شهية المخاطر', 'مقدار الخطر الذي تقبله المؤسسة سعيًا لأهدافها'],
                  ['ملكية الخطر', 'من يتحمل مسؤولية إدارة الخطر وقرار الاستجابة']]},
    ], [
        {'type': 'table', 'title': 'Section 1 terms', 'head': ['Term', 'Meaning'],
         'rows': [['Risk assurance', 'An independent assessment of how effectively risk management works in the organisation'],
                  ['Assurance map', 'A table linking key risks to the parties assuring them and the strength of that assurance'],
                  ['Reliance on others', 'Accepting another party’s work as evidence after judging competency, objectivity and method'],
                  ['Independence impairment', 'A situation weakening the objectivity of the function or the individual, reported and documented'],
                  ['Risk appetite', 'The amount of risk an organisation accepts in pursuit of its objectives'],
                  ['Risk ownership', 'Who carries responsibility for managing a risk and deciding the response']]},
    ]),
]

SUMMARY_AR = [
    'تأكيد إدارة المخاطر يجيب عن سؤال الفاعلية لا عن صحة القرار: هل المنظومة تعمل كما تقول الإدارة.',
    'التأكيد والاستشارة مسموحان، والخط الأحمر أن يصمّم المراجع ثم يراجع تصميمه دون إفصاح.',
    'الكفاءة شرط للتنفيذ: إن غابت تُشترى أو تُبنى أو يُبلَّغ عن القيد، ولا تُقلَّد بجودة أقل.',
    'الاستقلال حالة الوظيفة (تبعية وميزانية وخطة)، والموضوعية حالة الفرد؛ الإضرار يُوثَّق ويُبلَّغ.',
    'الاعتماد على عمل الآخرين يحتاج كفاءة وموضوعية ومنهجًا وأدلة قابلة للاختبار، ويُوثَّق نطاقه.',
    'خريطة التأكيد تكشف الفجوات والتكرار، وتُستخدم في تخطيط المراجعة لا في التزيين.',
    'المساهمة في الاستراتيجية مشروعة، وملكية العملية ممنوعة؛ تُكتب الحدود في الميثاق مسبقًا.',
]
SUMMARY_EN = [
    'Risk management assurance answers the effectiveness question, not the correctness of a decision: does the system work as management says.',
    'Assurance and consulting are both allowed; the red line is designing something and then auditing your own design without disclosure.',
    'Competency is a condition of execution: buy it, build it, or report the limitation, and never fake it at lower quality.',
    'Independence is a state of the function (reporting line, budget, plan); objectivity is a state of the individual; impairment is documented and reported.',
    'Relying on others needs competency, objectivity, method and testable evidence, and its scope is documented.',
    'The assurance map exposes gaps and duplication, and is used in audit planning rather than decoration.',
    'Contributing to strategy is legitimate; owning the process is not; write the boundaries into the charter in advance.',
]

MCQS = [
    {'ar': {'q': 'طلبت الإدارة من المراجع الداخلي أن يتولى إدارة سجل المخاطر بالكامل. ما التصرف المهني السليم؟',
            'opts': ['يقبل لأنه يرفع كفاءة الإدارة', 'يرفض ويوضّح تعارض الأدوار ويحصل على قرار مكتوب من لجنة المراجعة',
                     'يقبل بشرط أن يوقّع المدير على السجل', 'يقبل ويوكّل العمل لفريق الامتثال'],
            'a': 1, 'w': 'تولي إدارة السجل ينقل المراجع من التأكيد إلى التنفيذ فيحكم على عمله. الصواب: توضيح التعارض وعدم قبول الملكية، وتوثيق الموقف أمام لجنة المراجعة.'},
     'en': {'q': 'Management asks the internal auditor to take over running the risk register entirely. What is the sound professional response?',
            'opts': ['Accept, because it raises management’s capability', 'Decline, explain the role conflict, and obtain a written decision from the audit committee',
                     'Accept provided the director signs the register', 'Accept and delegate the work to compliance'],
            'a': 1, 'w': 'Owning the register moves the auditor from assurance into execution, so they judge their own work. The right answer is to explain the conflict, refuse ownership, and document the position with the audit committee.'}},

    {'ar': {'q': 'أي مما يلي يُعد إضرارًا بالاستقلال يحتاج إفصاحًا؟',
            'opts': ['المراجع حضر اجتماع لجنة المخاطر كمراقب', 'المراجع صمّم إطار المخاطر قبل سنتين ثم يراجعه الآن',
                     'المراجع استخدم تحليلات بيانات في المهمة', 'المراجع أجرى مقابلات مع مديري الإدارات'],
            'a': 1, 'w': 'مراجعة عمل صمّمه المراجع نفسه تهديد «المراجعة الذاتية» ويحتاج إفصاحًا وتقييدًا لقوة الرأي أو إسناد المهمة لطرف آخر. الحضور كمراقب والتحليلات والمقابلات لا تهدّد الموضوعية.'},
     'en': {'q': 'Which of the following is an independence impairment requiring disclosure?',
            'opts': ['The auditor attended a risk committee meeting as an observer', 'The auditor designed the risk framework two years ago and now audits it',
                     'The auditor used data analytics on the engagement', 'The auditor interviewed department managers'],
            'a': 1, 'w': 'Auditing work you designed is a self-review threat and needs disclosure plus a limited opinion or reassignment. Observing, analytics and interviews do not impair objectivity.'}},

    {'ar': {'q': 'قبل الاعتماد على عمل إدارة الامتثال، أي شرط ليس لازمًا؟',
            'opts': ['كفاءة الفريق', 'موضوعيته عن النشاط', 'منهج موثق', 'أن يكون تقريره باللغة الإنجليزية'],
            'a': 3, 'w': 'الشروط: الكفاءة والموضوعية والمنهج والأدلة القابلة للاختبار. لغة التقرير ليست شرطًا للاعتماد.'},
     'en': {'q': 'Before relying on compliance’s work, which condition is not required?',
            'opts': ['The team’s competency', 'Its objectivity from the activity', 'A documented method', 'That its report is in English'],
            'a': 3, 'w': 'The conditions are competency, objectivity, method and testable evidence. The language of the report is not one of them.'}},

    {'ar': {'q': 'سجل مخاطر يعرض كل المخاطر «منخفضة» بعد دخول أسواق جديدة. أول ما يفعله المراجع:',
            'opts': ['يقبل التقييم لأن الإدارة مسؤولة عنه', 'يختبر معقولية التقييم ويقارن السجل بالتغيّرات الاستراتيجية',
                     'يطلب إعادة التقييم من مدير المخاطر فقط', 'يضيف هو المخاطر الناقصة إلى السجل'],
            'a': 1, 'w': 'الفجوة غالبًا في التحديد لا التقييم، فيبدأ المراجع من التغيّرات (أسواق، منتجات، أنظمة، أشخاص) ويختبر المعقولية. إضافة المخاطر للسجل بنفسه تجعله مالكًا للعملية.'},
     'en': {'q': 'A register shows every risk as “low” after the company entered new markets. The auditor’s first step:',
            'opts': ['Accept the assessment because management owns it', 'Test whether the assessment is reasonable and compare the register with strategic change',
                     'Ask only the risk manager to redo the assessment', 'Add the missing risks to the register themselves'],
            'a': 1, 'w': 'The gap is usually in identification rather than assessment, so start from change (markets, products, systems, people) and test reasonableness. Adding the risks yourself makes you the process owner.'}},

    {'ar': {'q': 'ما الفرق الجوهري بين خدمة التأكيد والخدمة الاستشارية؟',
            'opts': ['الاستشارية أطول زمنًا', 'التأكيد يصدر حكمًا مستقلًا، والاستشارية تقدّم مشورة تبقى ملكية قرارها للإدارة',
                     'التأكيد يحتاج فريقًا أكبر', 'الاستشارية لا تحتاج معايير'],
            'a': 1, 'w': 'الفرق في طبيعة المخرج وملكية القرار: التأكيد حكم مستقل، والاستشارة مشورة تُنفّذها الإدارة. الزمن وحجم الفريق ليسا الفرق.'},
     'en': {'q': 'What is the essential difference between assurance and consulting?',
            'opts': ['Consulting takes longer', 'Assurance issues an independent judgement; consulting offers advice whose decision stays with management',
                     'Assurance needs a bigger team', 'Consulting needs no standards'],
            'a': 1, 'w': 'The difference is the nature of the output and who owns the decision: assurance is an independent judgement, consulting is advice management executes. Time and team size are not the difference.'}},

    {'ar': {'q': 'الوظيفة لا تملك كفاءة تقييم مخاطر الأمن السيبراني. أنسب تصرف:',
            'opts': ['تنفّذ المهمة بأقل جودة وتذكر القيد', 'تحصل على الكفاءة من الداخل أو الخارج أو تبلّغ عن القيد',
                     'تتجاهل الموضوع لأنه تقني', 'تعتمد كليًا على تقرير فريق الأمن'],
            'a': 1, 'w': 'المعايير تطلب كفاءة كافية: تُبنى أو تُشترى، وإلا يُبلَّغ عن القيد. التنفيذ بجودة أقل أو الاعتماد الكامل على المُدقَّق عليه مرفوض.'},
     'en': {'q': 'The function lacks competency to assess cyber risk. The most appropriate action:',
            'opts': ['Do the engagement at lower quality and note the limitation', 'Obtain the competency internally or externally, or report the limitation',
                     'Skip the topic because it is technical', 'Rely entirely on the security team’s report'],
            'a': 1, 'w': 'Standards require sufficient competency: develop it or procure it, otherwise report the limitation. Lower-quality execution, or total reliance on the auditee, is not acceptable.'}},

    {'ar': {'q': 'خريطة التأكيد تكون مفيدة أساسًا عندما:',
            'opts': ['تُعرض في الاجتماع السنوي فقط', 'تُستخدم في توجيه خطة المراجعة نحو الفجوات',
                     'تُعدّها الإدارة دون المراجعة', 'تغطي المخاطر المالية فقط'],
            'a': 1, 'w': 'قيمة الخريطة في قرار التخطيط: الفجوة أولى بالمهمة من منطقة مغطاة ثلاث مرات. عرضها دون أثر على الخطة يجعلها شكلية.'},
     'en': {'q': 'An assurance map is useful mainly when:',
            'opts': ['It is presented at the annual meeting only', 'It steers the audit plan towards the gaps',
                     'Management prepares it without internal audit', 'It covers financial risks only'],
            'a': 1, 'w': 'Its value is in the planning decision: a gap deserves an engagement before an area covered three times. Presenting it with no effect on the plan makes it decoration.'}},

    {'ar': {'q': 'أي مما يلي يهدّد الموضوعية أكثر من غيره؟',
            'opts': ['المراجع يشرف على تنفيذ خطة الاستجابة التي أوصى بها', 'المراجع يحضر اجتماعات المخاطر',
                     'المراجع يستخدم أداة تحليلات جديدة', 'المراجع يراجع خطرًا سبق أن راجعه العام الماضي'],
            'a': 0, 'w': 'الإشراف على التنفيذ يجعل المراجع مسؤولًا عن نتيجة سيحكم عليها لاحقًا، وهو تهديد مباشر للموضوعية. الباقي ممارسات عادية.'},
     'en': {'q': 'Which most threatens objectivity?',
            'opts': ['The auditor supervises implementation of the response plan they recommended', 'The auditor attends risk meetings',
                     'The auditor uses a new analytics tool', 'The auditor reviews a risk they reviewed last year'],
            'a': 0, 'w': 'Supervising implementation makes the auditor accountable for an outcome they will later judge, a direct objectivity threat. The rest are ordinary practice.'}},

    {'ar': {'q': 'المراجع الخارجي أصدر رأيًا على القوائم المالية. هل يعتمد عليه المراجع الداخلي في تأكيد ضوابط المخاطر؟',
            'opts': ['نعم دائمًا لأنه مستقل', 'لا مطلقًا لأنه خارجي', 'يعتمد في حدود ما غطّاه عمله بعد تقييم منهجه وأدلته', 'يعتمد فقط إذا وافقت الإدارة'],
            'a': 2, 'w': 'الاعتماد جزئي ومحدد النطاق: يُقيَّم المنهج والأدلة، ويُعتمد في حدود ما غطّاه العمل فقط. الاستقلال وحده لا يكفي، والرفض المطلق غير مهني أيضًا.'},
     'en': {'q': 'The external auditor issued an opinion on the financial statements. Can internal audit rely on it for risk control assurance?',
            'opts': ['Always, because they are independent', 'Never, because they are external', 'Within the scope their work covered, after assessing method and evidence', 'Only if management agrees'],
            'a': 2, 'w': 'Reliance is partial and scoped: assess the method and evidence, and rely only within what the work covered. Independence alone is not enough, and blanket refusal is equally unprofessional.'}},

    {'ar': {'q': '«شهية المخاطر» تعني:',
            'opts': ['قائمة المخاطر التي واجهتها المؤسسة', 'مقدار الخطر الذي تقبله المؤسسة سعيًا لأهدافها',
                     'عدد المخاطر في السجل', 'حدود التأمين التعاقدية'],
            'a': 1, 'w': 'شهية المخاطر قرار استراتيجي بمقدار الخطر المقبول، وليست قائمة ولا عددًا. وهي تُقرّها الإدارة واللجنة، لا المراجع.'},
     'en': {'q': '“Risk appetite” means:',
            'opts': ['The list of risks the organisation has faced', 'The amount of risk the organisation accepts in pursuit of its objectives',
                     'The number of risks in the register', 'The contractual limits of an insurance policy'],
            'a': 1, 'w': 'Risk appetite is a strategic decision about acceptable risk, not a list or a count. Management and the board set it, not the auditor.'}},

    {'ar': {'q': 'أراد مدير المخاطر أن يكتب فريق المراجعة فقرات التقييم في تقريره. البديل المهني:',
            'opts': ['الكتابة دون ذكر المشاركة', 'مراجعة المنهجية وإبداء ملاحظات موثقة ويبقى التقرير باسم الإدارة',
                     'رفض أي تعاون مع إدارة المخاطر', 'الكتابة ثم مراجعة التقرير لاحقًا'],
            'a': 1, 'w': 'التعاون المشروع أن تراجع المنهجية وتوثّق ملاحظاتك دون أن تصبح مؤلفًا للتقرير. الكتابة ثم مراجعة نفس التقرير أسوأ من الكتابة وحدها.'},
     'en': {'q': 'The risk manager wants the audit team to write the assessment paragraphs of its report. The professional alternative:',
            'opts': ['Write them without disclosing the involvement', 'Review the methodology and give documented comments while the report stays management’s',
                     'Refuse all cooperation with risk management', 'Write them and audit the report later'],
            'a': 1, 'w': 'Legitimate help is reviewing the methodology and documenting your comments without becoming the report’s author. Writing it and then auditing the same report is worse than writing it alone.'}},

    {'ar': {'q': 'التبعية التنظيمية السليمة لوظيفة المراجعة الداخلية تكون إلى:',
            'opts': ['المدير المالي', 'المدير التنفيذي', 'لجنة المراجعة أو ما يعادلها', 'مدير المخاطر'],
            'a': 2, 'w': 'التبعية للجنة المراجعة تحمي الوظيفة من نفوذ من تراجعه. التبعية للمدير المالي أو التنفيذي تخلق تعارضًا مباشرًا، ولمدير المخاطر تخلق مراجعة ذاتية.'},
     'en': {'q': 'The sound reporting line for internal audit is to:',
            'opts': ['The finance director', 'The chief executive', 'The audit committee or its equivalent', 'The risk manager'],
            'a': 2, 'w': 'Reporting to the audit committee protects the function from those it audits. Reporting to finance or the CEO creates a direct conflict, and to the risk manager creates self-review.'}},
]
