#!/usr/bin/env python3
"""
Expand FAQ schema from 4 → 6 questions for 6 thin articles across all 7 locales.
Patches both JSON-LD FAQPage schema and visible HTML FAQ section.
"""
from pathlib import Path

BASE = Path("/Users/okancimen/ClaudeProjects/mgnnetworks.com")

# {article_slug: {locale: [(q1, a1), (q2, a2)]}}
NEW_FAQS = {

    "10-benefits-of-part-time-work-for-students": {
        "en": [
            ("How many hours per week makes part-time work beneficial for students?",
             "Research consistently points to 8–15 hours per week as the range where students build real skills without academic decline. Under 8 hours a week, the experience is too fragmented to build lasting professional habits. Over 20 hours, academic performance typically suffers. The 10–15 hour window is where students report the highest transfer of professional skills alongside maintained grades."),
            ("Can online or remote part-time work build the same skills as an in-person job?",
             "Yes — remote roles develop communication, self-management, and digital tool proficiency that are directly transferable to professional employment. The key distinction is whether the role involves real deliverables reviewed by a named supervisor. A remote research or marketing role with weekly feedback and a verifiable reference letter outcome carries the same professional weight as an in-person placement — and in some respects is better preparation for the modern workplace, where remote and hybrid working is now standard."),
        ],
        "es": [
            ("¿Cuántas horas semanales hacen que el trabajo a tiempo parcial sea beneficioso para los estudiantes?",
             "Las investigaciones señalan consistentemente que 8–15 horas semanales es el rango en el que los estudiantes desarrollan habilidades reales sin deterioro académico. Por debajo de 8 horas semanales, la experiencia es demasiado fragmentada para construir hábitos profesionales duraderos. Por encima de 20 horas, el rendimiento académico típicamente empeora. El rango de 10–15 horas es donde los estudiantes reportan la mayor transferencia de habilidades profesionales junto con calificaciones mantenidas."),
            ("¿El trabajo a tiempo parcial online o remoto desarrolla las mismas habilidades que un trabajo presencial?",
             "Sí — los roles remotos desarrollan comunicación, autogestión y competencia en herramientas digitales directamente transferibles al empleo profesional. La distinción clave es si el rol implica entregables reales revisados por un supervisor identificado. Un rol remoto de investigación o marketing con retroalimentación semanal y una carta de referencia verificable tiene el mismo peso profesional que una práctica presencial — y en algunos aspectos es mejor preparación para el mercado laboral moderno, donde el trabajo remoto e híbrido es ahora estándar."),
        ],
        "fr": [
            ("Combien d'heures par semaine rend le travail à temps partiel bénéfique pour les étudiants ?",
             "La recherche indique systématiquement que 8 à 15 heures par semaine est la plage où les étudiants développent de véritables compétences sans déclin académique. En dessous de 8 heures par semaine, l'expérience est trop fragmentée pour développer des habitudes professionnelles durables. Au-delà de 20 heures, les performances académiques souffrent généralement. La fenêtre de 10 à 15 heures est celle où les étudiants rapportent le plus grand transfert de compétences professionnelles tout en maintenant leurs résultats."),
            ("Le travail à temps partiel en ligne ou à distance développe-t-il les mêmes compétences qu'un emploi en présentiel ?",
             "Oui — les rôles à distance développent la communication, l'autonomie et la maîtrise des outils numériques directement transférables à l'emploi professionnel. La distinction clé est de savoir si le rôle implique de vraies livrables examinées par un superviseur identifié. Un rôle de recherche ou de marketing à distance avec des retours hebdomadaires et une lettre de référence vérifiable a le même poids professionnel qu'un stage en présentiel — et constitue dans certains cas une meilleure préparation au marché du travail actuel, où le travail hybride est désormais la norme."),
        ],
        "ru": [
            ("Сколько часов в неделю нужно работать, чтобы подработка была полезной для студентов?",
             "Исследования последовательно указывают на 8–15 часов в неделю как на диапазон, в котором студенты развивают реальные навыки без снижения академических показателей. Менее 8 часов в неделю — опыт слишком фрагментирован для выработки устойчивых профессиональных привычек. Более 20 часов — успеваемость, как правило, ухудшается. Диапазон 10–15 часов — это тот уровень, при котором студенты отмечают наибольший перенос профессиональных навыков при сохранении академических результатов."),
            ("Дают ли онлайн или удалённая подработка те же навыки, что и очная работа?",
             "Да — удалённые роли развивают коммуникацию, самоуправление и владение цифровыми инструментами, непосредственно применимые в профессиональной деятельности. Ключевое различие — наличие реальных результатов, проверяемых конкретным руководителем. Удалённая роль в исследованиях или маркетинге с еженедельной обратной связью и верифицируемым рекомендательным письмом имеет такой же профессиональный вес, что и очное стажирование — а в ряде аспектов лучше готовит к современному рынку труда, где гибридная работа стала нормой."),
        ],
        "tr": [
            ("Öğrencilerin yarı zamanlı çalışmadan gerçek fayda sağlaması için haftada kaç saat çalışması gerekir?",
             "Araştırmalar, akademik düşüş yaşamadan gerçek beceriler geliştirilen aralık olarak haftada 8–15 saati tutarlı biçimde göstermektedir. Haftada 8 saatin altında deneyim, kalıcı mesleki alışkanlıklar için çok parçalıdır. 20 saatin üzerinde akademik performans genellikle olumsuz etkilenir. 10–15 saatlik pencere, öğrencilerin not düzeyini korurken en yüksek mesleki beceri aktarımını bildirdiği aralıktır."),
            ("Online veya uzaktan yarı zamanlı çalışma, yüz yüze işle aynı becerileri kazandırır mı?",
             "Evet — uzaktan roller, profesyonel istihdama doğrudan aktarılabilecek iletişim, öz-yönetim ve dijital araç yetkinliği geliştirir. Temel fark, rolün adı belirli bir denetçi tarafından incelenen gerçek çıktılar içermesidir. Haftalık geri bildirim ve doğrulanabilir referans mektubu içeren uzaktan bir araştırma veya pazarlama rolü, yüz yüze stajla aynı mesleki değeri taşır — üstelik uzaktan ve hibrit çalışmanın norm hâline geldiği modern iş dünyasına bazı açılardan daha iyi hazırlar."),
        ],
        "ar": [
            ("كم ساعة في الأسبوع يجب أن يعمل الطالب بدوام جزئي لتحقيق فائدة حقيقية؟",
             "تشير الأبحاث باستمرار إلى أن 8-15 ساعة في الأسبوع هي النطاق الذي يطور فيه الطلاب مهارات حقيقية دون تراجع أكاديمي. أقل من 8 ساعات، تكون التجربة مجزأة للغاية لبناء عادات مهنية راسخة. أكثر من 20 ساعة، يتأثر الأداء الأكاديمي عادةً سلباً. نافذة 10-15 ساعة هي تلك التي يُبلّغ فيها الطلاب عن أعلى مستوى من نقل المهارات المهنية مع الحفاظ على نتائجهم الدراسية."),
            ("هل يُنمّي العمل الجزئي عبر الإنترنت أو عن بُعد المهارات ذاتها التي يُنمّيها العمل الحضوري؟",
             "نعم — تُنمّي الأدوار عن بُعد مهارات التواصل وإدارة الذات وإتقان الأدوات الرقمية القابلة للتحويل مباشرةً إلى التوظيف المهني. الفارق الجوهري هو ما إذا كان الدور يتضمن مخرجات حقيقية يراجعها مشرف معيّن. دور بحث أو تسويق عن بُعد مع تغذية راجعة أسبوعية وخطاب مرجعي قابل للتحقق يحمل الوزن المهني ذاته كالتدريب الحضوري — بل إنه أحياناً إعداد أفضل لسوق العمل الحديث حيث أصبح العمل عن بُعد والهجين معياراً."),
        ],
        "cn": [
            ("学生兼职每周工作多少小时才能真正获益？",
             "研究一致表明，每周8–15小时是学生在不影响学业的情况下培养真实职业技能的最佳区间。每周不足8小时，经历过于碎片化，难以养成持久的职业习惯；超过20小时则通常会对学业表现产生负面影响。10–15小时这一窗口期，学生能在保持学业成绩的同时获得最高的职业技能转化率。"),
            ("线上或远程兼职能培养与实地工作相同的技能吗？",
             "可以——远程岗位能培养沟通能力、自我管理能力以及数字工具熟练度，这些都可直接转化为职业竞争力。关键区别在于该岗位是否有具名督导审查真实的工作成果。一个每周获得反馈、并以可核实推荐信为结果的远程研究或营销岗位，其专业价值与实地实习相当——而且在某些方面更能帮助学生适应现代职场，因为远程和混合办公已成为新常态。"),
        ],
    },

    "best-part-time-jobs-for-students": {
        "en": [
            ("Are remote or online part-time jobs as valuable as in-person ones for students?",
             "Yes — and in some cases more so. Remote roles require students to demonstrate written communication, self-management, and professional digital tool use — skills directly transferable to graduate employment. The key distinction is whether the role involves real deliverables reviewed by a named supervisor. A remote marketing research role with weekly feedback and a reference letter outcome is significantly more valuable than an in-person cash-handling job with no formal learning component."),
            ("What part-time work does not look good on a university application?",
             "Work with no learning component and no supervisor who can confirm your contribution. The specific job title matters less than what you can say about it: a retail or hospitality job where you handled customer problems and built communication skills is worth listing. A job where you did the same repetitive task for six months with nothing to show for it adds little. University personal statements require you to reflect on what you learned — if you cannot explain what the experience taught you in professional terms, its value in an application is low."),
        ],
        "es": [
            ("¿El trabajo a tiempo parcial remoto u online es tan valioso como el presencial para los estudiantes?",
             "Sí — y en algunos casos más. Los roles remotos exigen a los estudiantes demostrar comunicación escrita, autogestión y uso profesional de herramientas digitales, habilidades directamente transferibles al empleo tras la graduación. La distinción clave es si el rol implica entregables reales revisados por un supervisor identificado. Un rol remoto de investigación de marketing con retroalimentación semanal y una carta de referencia es significativamente más valioso que un trabajo presencial de caja sin componente formativo."),
            ("¿Qué trabajo a tiempo parcial no queda bien en una solicitud universitaria?",
             "El trabajo sin componente de aprendizaje y sin supervisor que pueda confirmar tu contribución. El título del puesto importa menos que lo que puedas decir sobre él: un trabajo en comercio o hostelería donde gestionaste problemas de clientes y desarrollaste habilidades comunicativas vale la pena. Un trabajo donde realizaste la misma tarea repetitiva durante meses sin nada que mostrar añade poco. Las declaraciones personales universitarias exigen reflexionar sobre lo aprendido — si no puedes explicarlo en términos profesionales, su valor en una solicitud es bajo."),
        ],
        "fr": [
            ("Les emplois à temps partiel à distance ou en ligne sont-ils aussi valorisants pour les étudiants que les emplois en présentiel ?",
             "Oui — et dans certains cas davantage. Les rôles à distance exigent des étudiants qu'ils démontrent une communication écrite, une autonomie et une maîtrise des outils numériques professionnels — des compétences directement transférables à l'emploi post-diplôme. La distinction clé est de savoir si le rôle implique de vraies livrables examinées par un superviseur identifié. Un rôle de recherche marketing à distance avec des retours hebdomadaires et une lettre de référence est significativement plus valorisant qu'un emploi en présentiel sans composante formatrice."),
            ("Quel type de travail à temps partiel n'est pas valorisant pour une candidature universitaire ?",
             "Le travail sans composante d'apprentissage et sans superviseur pouvant confirmer votre contribution. Le titre du poste importe moins que ce que vous pouvez en dire : un emploi en commerce ou en hôtellerie où vous avez géré des problèmes clients et développé des compétences de communication mérite d'être mentionné. Un emploi où vous avez effectué la même tâche répétitive pendant des mois sans rien à montrer apporte peu. Les lettres de motivation universitaires exigent de réfléchir à ce que l'on a appris — si vous ne pouvez pas l'expliquer en termes professionnels, sa valeur dans une candidature est faible."),
        ],
        "ru": [
            ("Так же ли ценна удалённая или онлайн-подработка для студентов, как и очная работа?",
             "Да — а порой и более. Удалённые роли требуют от студентов навыков письменной коммуникации, самоорганизации и профессионального использования цифровых инструментов — умений, напрямую применимых в профессиональной деятельности. Ключевое различие — наличие реальных результатов, проверяемых конкретным руководителем. Удалённая роль в маркетинговых исследованиях с еженедельной обратной связью и рекомендательным письмом значительно ценнее очной кассовой работы без учебного компонента."),
            ("Какая подработка не произведёт впечатления при поступлении в университет?",
             "Работа без учебного компонента и без руководителя, способного подтвердить ваш вклад. Название должности важно меньше, чем то, что вы можете о ней рассказать: работа в торговле или сфере обслуживания, где вы решали проблемы клиентов и развивали коммуникативные навыки, заслуживает упоминания. Работа, где вы полгода выполняли одно и то же однотипное задание без видимых результатов, практически ничего не добавляет. Личные заявления для университетов требуют рефлексии о полученном опыте — если вы не можете объяснить его в профессиональных терминах, его ценность в заявке невелика."),
        ],
        "tr": [
            ("Uzaktan veya online yarı zamanlı işler öğrenciler için yüz yüze çalışma kadar değerli midir?",
             "Evet — ve bazı durumlarda daha fazla. Uzaktan roller, öğrencilerin doğrudan mezun istihdamına aktarılabilecek yazılı iletişim, öz-yönetim ve profesyonel dijital araç kullanımı sergilemelerini gerektirir. Temel fark, rolün adı belirli bir denetçi tarafından incelenen gerçek çıktılar içerip içermediğidir. Haftalık geri bildirim ve referans mektubu sonucu olan uzaktan bir pazarlama araştırması rolü, resmi öğrenme bileşeni olmayan yüz yüze bir kasada çalışmaktan çok daha değerlidir."),
            ("Hangi yarı zamanlı çalışma üniversite başvurusunda işe yaramaz?",
             "Öğrenme bileşeni olmayan ve katkınızı doğrulayabilecek bir denetçisi bulunmayan çalışma. Spesifik iş unvanı değil, bu deneyim hakkında neler söyleyebileceğiniz önemlidir: Müşteri sorunlarını çözdüğünüz ve iletişim becerilerinizi geliştirdiğiniz bir perakende veya konaklama işi listelemeye değer. Aylar boyunca aynı tekrarlayan görevi yaptığınız ve gösterecek hiçbir şeyinizin olmadığı bir iş çok az şey katar. Üniversite kişisel ifadeleri ne öğrendiğinizi yansıtmanızı gerektirir — bunu mesleki terimlerle açıklayamazsanız, başvurudaki değeri düşüktür."),
        ],
        "ar": [
            ("هل الوظائف الجزئية عن بُعد أو عبر الإنترنت بنفس قيمة الوظائف الحضورية للطلاب؟",
             "نعم — وفي بعض الأحيان أكثر. تتطلب الأدوار عن بُعد من الطلاب إظهار التواصل الكتابي والإدارة الذاتية والاستخدام المهني للأدوات الرقمية — مهارات قابلة للتحويل مباشرةً إلى التوظيف بعد التخرج. الفارق الجوهري هو ما إذا كان الدور يتضمن مخرجات حقيقية يراجعها مشرف معيّن. دور بحث تسويقي عن بُعد مع تغذية راجعة أسبوعية وخطاب مرجعي قابل للتحقق أكثر قيمة بكثير من عمل حضوري لا يتضمن أي مكوّن تعليمي."),
            ("أي نوع من العمل الجزئي لا يُعزّز طلب الالتحاق بالجامعة؟",
             "العمل دون مكوّن تعليمي وبدون مشرف يمكنه تأكيد مساهمتك. مسمى الوظيفة أقل أهمية مما يمكنك قوله عنها: وظيفة في التجزئة أو الضيافة حيث تعاملت مع مشكلات العملاء وطورت مهارات التواصل تستحق الذكر. أما الوظيفة التي أدّيت فيها نفس المهمة المتكررة لأشهر دون ما يُثبت ذلك، فتضيف القليل. تتطلب خطابات الالتحاق بالجامعات التأمل فيما تعلمته — إذا لم تستطع شرحه بمصطلحات مهنية، فقيمته في الطلب ضئيلة."),
        ],
        "cn": [
            ("远程或线上兼职工作对学生的价值与实地工作相当吗？",
             "是的——甚至在某些方面更胜一筹。远程岗位要求学生展示书面沟通、自我管理和数字工具的专业运用能力，这些技能都可直接转化为毕业后的就业竞争力。关键区别在于该岗位是否有具名督导审查真实工作成果。一个每周获得反馈并以可核实推荐信为结果的远程营销研究岗位，远比一个没有任何学习内容的实地收银工作更有价值。"),
            ("什么样的兼职工作对大学申请没有帮助？",
             "没有学习内容、也没有能证明你贡献的督导的工作。具体职称并不重要，重要的是你能说出什么。在零售或服务业处理客户问题、锻炼沟通能力的工作值得一提；但数月来做同一件重复性工作、毫无成果可言的工作几乎毫无意义。大学个人陈述要求你反思所学，若无法用专业语言加以阐述，其在申请中的价值便微乎其微。"),
        ],
    },

    "how-to-get-work-experience-as-a-student": {
        "en": [
            ("How do I get work experience if I keep getting rejected?",
             "Most early rejections come from applications that are too broad or use generic cover messages. Narrow the target: apply to fewer, more specific roles and explain why you are interested in that particular organisation. If you have no formal experience, start with structured programmes (fellowships, volunteering with defined deliverables) rather than competitive internships. Getting one good piece of experience removes the 'no experience' barrier for all subsequent applications — the first reference letter is always the hardest to earn."),
            ("Does volunteering count as work experience for a university application?",
             "Yes — but the quality of the volunteering matters. Volunteering that involved a named organisation, supervised tasks, and produced a tangible output (a report, an event, a project you ran) counts meaningfully. General helping without defined responsibilities carries less weight. If your volunteering was supervised and you can ask the organisation for a reference letter documenting what you did and what standard you met, it carries the same weight as formal work experience for most university applications."),
        ],
        "es": [
            ("¿Cómo consigo experiencia laboral si siguen rechazándome?",
             "La mayoría de los rechazos iniciales se deben a solicitudes demasiado genéricas. Concéntrate: solicita menos puestos pero más específicos y explica por qué te interesa esa organización en particular. Si no tienes experiencia formal, empieza por programas estructurados (becas, voluntariado con entregables definidos) en lugar de prácticas competitivas. Conseguir una buena experiencia elimina la barrera del 'sin experiencia' para todas las solicitudes posteriores — la primera carta de referencia siempre es la más difícil de obtener."),
            ("¿El voluntariado cuenta como experiencia laboral para una solicitud universitaria?",
             "Sí — pero la calidad del voluntariado importa. El voluntariado en una organización reconocida, con tareas supervisadas y un resultado tangible (un informe, un evento, un proyecto que gestionaste) cuenta de forma significativa. La ayuda general sin responsabilidades definidas tiene menos peso. Si tu voluntariado fue supervisado y puedes pedir a la organización una carta de referencia que documente lo que hiciste y el nivel alcanzado, tendrá el mismo valor que una experiencia laboral formal para la mayoría de las solicitudes universitarias."),
        ],
        "fr": [
            ("Comment obtenir une expérience professionnelle si je suis constamment refusé ?",
             "La plupart des refus précoces proviennent de candidatures trop génériques. Ciblez mieux : postulez à moins de rôles mais plus spécifiques, et expliquez pourquoi vous vous intéressez à cette organisation en particulier. Si vous n'avez pas d'expérience formelle, commencez par des programmes structurés (fellowships, bénévolat avec des livrables définis) plutôt que des stages compétitifs. Obtenir une bonne première expérience supprime la barrière du 'sans expérience' pour toutes les candidatures suivantes — la première lettre de référence est toujours la plus difficile à obtenir."),
            ("Le bénévolat compte-t-il comme expérience professionnelle pour une candidature universitaire ?",
             "Oui — mais la qualité du bénévolat compte. Le bénévolat dans une organisation reconnue, avec des tâches supervisées et un résultat tangible (un rapport, un événement, un projet que vous avez géré) compte de manière significative. L'aide générale sans responsabilités définies a moins de poids. Si votre bénévolat était supervisé et que vous pouvez demander à l'organisation une lettre de référence documentant ce que vous avez fait et le standard atteint, elle aura le même poids qu'une expérience professionnelle formelle pour la plupart des candidatures universitaires."),
        ],
        "ru": [
            ("Как получить опыт работы, если меня постоянно отклоняют?",
             "Большинство ранних отказов связано с чересчур широкими или шаблонными заявками. Сузьте цель: подавайте заявки на меньшее число конкретных позиций и объясняйте, почему именно эта организация вас интересует. Если у вас нет формального опыта, начинайте со структурированных программ (стипендий, волонтёрства с чёткими задачами), а не с конкурентных стажировок. Первый хороший опыт снимает барьер 'без опыта' для всех последующих заявок — первое рекомендательное письмо всегда получить сложнее всего."),
            ("Считается ли волонтёрство опытом работы при поступлении в университет?",
             "Да — но важно качество волонтёрства. Волонтёрство в известной организации с курируемыми задачами и ощутимым результатом (отчёт, мероприятие, проект, который вы вели) значимо учитывается. Общая помощь без чётких обязанностей имеет меньший вес. Если ваше волонтёрство было под руководством и вы можете попросить организацию выдать рекомендательное письмо с описанием выполненной работы и достигнутого уровня — оно будет иметь такой же вес, как формальный профессиональный опыт, для большинства университетских заявок."),
        ],
        "tr": [
            ("Sürekli reddediliyorsam nasıl iş deneyimi kazanabilirim?",
             "Erken redlerin çoğu çok geniş kapsamlı veya genel başvuru mektupları kullanan başvurulardan kaynaklanır. Hedefi daraltın: daha az ama daha spesifik rollere başvurun ve neden o kuruluşla ilgilendiğinizi açıklayın. Resmi deneyiminiz yoksa, rekabetçi stajlar yerine yapılandırılmış programlarla (burslar, tanımlanmış çıktıları olan gönüllülük) başlayın. Bir iyi deneyim, 'deneyimsiz' engeli için kapıları açar — ilk referans mektubu her zaman kazanılması en zor olandır."),
            ("Üniversite başvurusu için gönüllülük iş deneyimi olarak sayılır mı?",
             "Evet — ama gönüllülüğün kalitesi önemlidir. Tanınmış bir kuruluşta denetimli görevler ve somut bir çıktı (bir rapor, bir etkinlik, yönettiğiniz bir proje) içeren gönüllülük anlamlı biçimde sayılır. Tanımlı sorumluluklar olmadan genel yardım daha az ağırlık taşır. Gönüllülüğünüz denetimli olduysa ve kuruluştan ne yaptığınızı ve hangi standartta gerçekleştirdiğinizi belgeleyen bir referans mektubu isteyebiliyorsanız, çoğu üniversite başvurusu için resmi iş deneyimiyle aynı değeri taşır."),
        ],
        "ar": [
            ("كيف أحصل على خبرة عملية إذا ظللت أُرفض؟",
             "معظم الرفضات المبكرة تأتي من طلبات واسعة جداً أو تستخدم رسائل تغطية عامة. ضيّق الهدف: تقدّم لأدوار أقل لكن أكثر تحديداً واشرح سبب اهتمامك بتلك المنظمة تحديداً. إذا لم يكن لديك خبرة رسمية، فابدأ بالبرامج المنظمة (المنح الدراسية، التطوع مع مخرجات محددة) بدلاً من التدريبات التنافسية. الحصول على تجربة جيدة واحدة يزيل عائق 'لا خبرة' من جميع الطلبات اللاحقة — خطاب المرجعية الأول هو دائماً الأصعب في الحصول عليه."),
            ("هل يُحتسب التطوع خبرة عملية لطلب الالتحاق بالجامعة؟",
             "نعم — لكن جودة التطوع مهمة. التطوع في منظمة معروفة، مع مهام تحت إشراف ومخرج ملموس (تقرير، فعالية، مشروع أدرته) يُحتسب بشكل هادف. المساعدة العامة دون مسؤوليات محددة أقل أهمية. إذا كان تطوعك تحت إشراف وتستطيع أن تطلب من المنظمة خطاباً مرجعياً يوثّق ما أنجزته والمستوى الذي بلغته، فسيحمل نفس الوزن الذي تحمله الخبرة المهنية الرسمية في معظم طلبات الالتحاق بالجامعات."),
        ],
        "cn": [
            ("如果屡遭拒绝，我该如何获得实习经历？",
             "大多数早期拒绝源于投递范围过广或使用了千篇一律的求职信。缩小目标：申请更少但更具针对性的岗位，解释为何你对该特定机构感兴趣。如果没有正式经历，先从结构化项目（奖学金、有明确任务的志愿服务）入手，而不是竞争激烈的实习。有一段好的经历就能打破'无经验'的壁垒——第一封推荐信永远是最难获得的。"),
            ("志愿服务算作大学申请的工作经历吗？",
             "算——但志愿服务的质量很重要。在正规机构、有督导指导、产出了可见成果（报告、活动、主导的项目）的志愿服务具有实质意义；而没有明确职责的一般帮忙则分量较轻。如果你的志愿服务有督导、能向机构申请一封记录你完成内容和达到标准的推荐信，它的分量与大多数大学申请中的正式工作经历相当。"),
        ],
    },

    "how-to-write-a-cv-with-no-experience": {
        "en": [
            ("Should I include a personal statement or objective on a student CV?",
             "Yes — a 2–3 sentence personal statement at the top of a student CV works well because it immediately tells the reader who you are and what you are seeking. Keep it specific: state your field of interest, your strongest relevant skill, and what you are looking for. Avoid phrases like 'hardworking and motivated' — these appear on nearly every student CV and add nothing. Good example: 'First-year economics student with a strong interest in data analysis and experience using Python for academic research projects. Looking for a part-time research or data role.' That is more memorable than any generic summary."),
            ("How do I list self-taught skills or online courses on a CV with no experience?",
             "List them in a skills or education section, not in work experience. Include the platform or provider (Coursera, edX, Khan Academy, freeCodeCamp), the specific course or skill, and the year. If you completed a certification with an assessment, include the certificate name. The strength of self-taught skills depends on what you can demonstrate: if you learned Python and built a data project, the project matters more than the course. Link to GitHub, a portfolio, or any public output wherever possible — a URL is significantly more persuasive than a course listing alone."),
        ],
        "es": [
            ("¿Debo incluir un perfil o objetivo profesional en un CV de estudiante?",
             "Sí — un perfil de 2–3 oraciones al inicio del CV de un estudiante funciona bien porque indica inmediatamente al lector quién eres y qué buscas. Sé específico: menciona tu área de interés, tu habilidad relevante más destacada y lo que buscas. Evita frases como 'trabajador y motivado' — aparecen en casi todos los CV de estudiantes y no añaden nada. Buen ejemplo: 'Estudiante de primer año de Economía con especial interés en el análisis de datos y experiencia usando Python en proyectos académicos. Busco un rol a tiempo parcial en investigación o datos.' Eso es más memorable que cualquier resumen genérico."),
            ("¿Cómo incluyo habilidades autodidactas o cursos online en un CV sin experiencia?",
             "Inclúyelos en una sección de habilidades o educación, no en experiencia laboral. Indica la plataforma o proveedor (Coursera, edX, Khan Academy, freeCodeCamp), el curso o habilidad específica y el año. Si completaste una certificación con evaluación, incluye el nombre del certificado. La fortaleza de las habilidades autodidactas depende de lo que puedas demostrar: si aprendiste Python y construiste un proyecto de datos, el proyecto importa más que el curso. Enlaza a GitHub, un portafolio o cualquier resultado público — una URL es significativamente más convincente que una lista de cursos."),
        ],
        "fr": [
            ("Dois-je inclure un profil ou un objectif personnel sur un CV étudiant ?",
             "Oui — un profil de 2–3 phrases en haut d'un CV étudiant est efficace car il indique immédiatement au lecteur qui vous êtes et ce que vous recherchez. Soyez précis : indiquez votre domaine d'intérêt, votre compétence pertinente la plus forte et ce que vous cherchez. Évitez les formules comme 'travailleur et motivé' — elles figurent sur presque tous les CV étudiants et n'apportent rien. Bon exemple : 'Étudiant en première année d'économie, très intéressé par l'analyse de données, avec une expérience de Python dans des projets de recherche académique. Je recherche un rôle à temps partiel en recherche ou données.' C'est plus mémorable que n'importe quel résumé générique."),
            ("Comment indiquer des compétences autodidactes ou des cours en ligne sur un CV sans expérience ?",
             "Listez-les dans une section compétences ou formation, pas dans l'expérience professionnelle. Indiquez la plateforme ou le prestataire (Coursera, edX, Khan Academy, freeCodeCamp), le cours ou la compétence spécifique, et l'année. Si vous avez obtenu une certification avec évaluation, incluez le nom du certificat. La valeur des compétences autodidactes dépend de ce que vous pouvez démontrer : si vous avez appris Python et réalisé un projet de données, le projet compte plus que le cours. Ajoutez un lien vers GitHub, un portfolio ou tout résultat public — une URL est bien plus persuasive qu'une simple liste de cours."),
        ],
        "ru": [
            ("Стоит ли включать профессиональный профиль или цель в студенческое резюме?",
             "Да — 2–3 предложения в начале студенческого резюме работают хорошо, поскольку сразу сообщают читателю, кто вы и что ищете. Будьте конкретны: укажите сферу интересов, наиболее сильный релевантный навык и то, что вы ищете. Избегайте фраз вроде «трудолюбивый и мотивированный» — они встречаются почти в каждом студенческом резюме и ничего не добавляют. Хороший пример: «Студент первого курса экономического факультета с интересом к анализу данных и опытом работы с Python в учебных исследовательских проектах. Ищу роль с частичной занятостью в области исследований или данных.» Это запоминается лучше любого шаблонного резюме."),
            ("Как указать самостоятельно изученные навыки или онлайн-курсы в резюме без опыта?",
             "Перечислите их в разделе навыков или образования, а не в опыте работы. Укажите платформу или провайдера (Coursera, edX, Khan Academy, freeCodeCamp), конкретный курс или навык и год. Если вы прошли сертификацию с оценкой, включите название сертификата. Ценность самостоятельно освоенных навыков определяется тем, что вы можете продемонстрировать: если вы изучили Python и создали проект с данными — проект важнее курса. Приложите ссылку на GitHub, портфолио или любой публичный результат — URL значительно убедительнее, чем просто список курсов."),
        ],
        "tr": [
            ("Öğrenci CV'sine kişisel bir profil veya hedef eklemeli miyim?",
             "Evet — öğrenci CV'sinin en üstündeki 2–3 cümlelik bir kişisel profil iyi çalışır, çünkü okuyucuya kim olduğunuzu ve ne aradığınızı hemen bildirir. Spesifik olun: ilgi alanınızı, en güçlü ilgili beceri veya özelliğinizi ve ne aradığınızı belirtin. 'Çalışkan ve motive' gibi ifadelerden kaçının — bunlar neredeyse her öğrenci CV'sinde yer alır ve hiçbir şey katmaz. İyi örnek: 'Akademik araştırma projelerinde Python kullanma deneyimiyle veri analizine güçlü ilgi duyan ilk yıl ekonomi öğrencisi. Araştırma veya veri alanında yarı zamanlı bir rol arıyorum.' Bu, herhangi bir genel özetden daha akılda kalıcıdır."),
            ("Deneyimsiz bir CV'de kendi kendime öğrenilen beceriler veya online kurslar nasıl listelenir?",
             "Bunları iş deneyiminde değil, beceriler veya eğitim bölümünde listeleyin. Platform veya sağlayıcıyı (Coursera, edX, Khan Academy, freeCodeCamp), spesifik kurs veya beceriyi ve yılı belirtin. Değerlendirmeli bir sertifika tamamladıysanız sertifika adını ekleyin. CV'deki kendi kendine öğrenilen becerilerin gücü neyi gösterebileceğinize bağlıdır: Python öğrendiyseniz ve bir veri projesi oluşturduysanız, kurs yerine proje önemlidir. Mümkün olan her yerde GitHub'a, bir portfolyoya veya herhangi bir herkese açık çıktıya bağlantı verin — bir URL, yalnızca bir kurs listesinden çok daha ikna edicidir."),
        ],
        "ar": [
            ("هل يجب أن أُدرج ملخصاً شخصياً أو هدفاً في سيرتي الذاتية كطالب؟",
             "نعم — جملتان إلى ثلاث جمل في أعلى سيرة الطالب الذاتية تعمل بشكل جيد لأنها تخبر القارئ فوراً بمن أنت وما الذي تبحث عنه. كن محدداً: اذكر مجال اهتمامك، ومهارتك الأقوى ذات الصلة، وما الذي تبحث عنه. تجنب عبارات مثل 'مجتهد ومتحمس' — تظهر في كل سيرة ذاتية تقريباً ولا تضيف شيئاً. مثال جيد: 'طالب في السنة الأولى من الاقتصاد، مهتم بتحليل البيانات ولديّ خبرة في استخدام Python. أبحث عن دور بحثي بدوام جزئي.' هذا أكثر تميزاً من أي ملخص عام."),
            ("كيف أُدرج مهارات تعلّمتها بنفسي أو دورات عبر الإنترنت في سيرة ذاتية بدون خبرة؟",
             "أدرجها في قسم المهارات أو التعليم، ليس في قسم الخبرة العملية. اذكر المنصة أو المزود (Coursera أو edX أو Khan Academy أو freeCodeCamp)، والدورة أو المهارة المحددة، والسنة. إذا أكملت شهادة مع تقييم، أضف اسم الشهادة. تعتمد قوة المهارات المكتسبة ذاتياً على ما يمكنك إثباته: إذا تعلّمت Python وبنيت مشروع بيانات، فالمشروع أهم من الدورة. أضف رابطاً إلى GitHub أو مجموعة أعمال كلما أمكن — الرابط أكثر إقناعاً بكثير من مجرد قائمة بالدورات."),
        ],
        "cn": [
            ("学生简历是否应该包含个人简介或目标陈述？",
             "是的——在学生简历顶部写2–3句个人简介效果很好，因为它能立即告诉读者你是谁、你在寻找什么。保持具体：说明你的兴趣领域、最强的相关技能，以及你在寻找什么。避免'勤奋上进'之类的套话——这类词几乎出现在每份学生简历上，毫无意义。好的示例：'经济学一年级学生，对数据分析有浓厚兴趣，有在学术研究项目中使用Python的经验，求一份兼职研究或数据岗位。'这比任何套话都更令人印象深刻。"),
            ("如何在没有经验的简历上列出自学技能或在线课程？",
             "将它们列在技能或教育经历部分，而非工作经历。注明平台或机构（Coursera、edX、Khan Academy、freeCodeCamp）、具体课程或技能名称和年份。如果完成了有考核的认证，请写明证书名称。自学技能在简历上的分量取决于你能展示什么：如果你学了Python并做了数据项目，项目比课程更重要。尽量附上GitHub、作品集或任何公开成果的链接——链接比课程列表更有说服力。"),
        ],
    },

    "how-to-write-an-english-cv-for-university": {
        "en": [
            ("What is the difference between a CV and a résumé for university applications?",
             "In the context of university applications, the terms are sometimes used interchangeably but differ by country convention. A CV (Curriculum Vitae) is the standard term in the UK, Europe, Australia, and most of Asia — it may be 1–2 pages for undergraduates and covers academic history fully. A résumé is the standard US and Canadian term — typically 1 page and more skills-focused. For international university applications, follow the convention of the country you are applying to: UK, EU, and Australian universities expect a CV; US and Canadian applicants usually submit an activities résumé or no CV at all, as other application materials cover the same ground."),
            ("Should I list all my school subjects on an English CV for a university application?",
             "No — list only results that are strong and relevant. Include your overall qualification (IB score, A-Level results, or national leaving exam grades), the grades achieved, and any subjects directly relevant to the degree you are applying for. If your results are mixed, focus on the subjects where you performed best and that are relevant to your programme. Only list all subjects if the results are uniformly strong. Poor grades in unrelated subjects are better left unlisted than explained away — admissions committees draw more negative conclusions from a weak result that is listed than from one that is omitted."),
        ],
        "es": [
            ("¿Cuál es la diferencia entre un CV y un résumé para las solicitudes universitarias?",
             "En el contexto de las solicitudes universitarias, los términos se usan a veces indistintamente, pero difieren según el país. Un CV (Curriculum Vitae) es el término estándar en el Reino Unido, Europa, Australia y gran parte de Asia — puede ser de 1–2 páginas para estudiantes de grado y cubre el historial académico completo. Un résumé es el término estándar en EE. UU. y Canadá — típicamente 1 página y más centrado en habilidades. Para solicitudes universitarias internacionales, sigue la convención del país al que solicitas: las universidades del Reino Unido, UE y Australia esperan un CV; los solicitantes estadounidenses y canadienses generalmente presentan un résumé de actividades."),
            ("¿Debo listar todas mis asignaturas en un CV en inglés para una solicitud universitaria?",
             "No — incluye solo los resultados que sean sólidos y relevantes. Incluye tu titulación general (puntuación IB, notas de A-Level o resultados del examen de selectividad nacional), las calificaciones obtenidas y cualquier asignatura directamente relevante para el grado que solicitas. Si tus resultados son mixtos, céntrate en las asignaturas donde tuviste mejor rendimiento y que sean relevantes para tu programa. Solo lista todas las asignaturas si los resultados son uniformemente buenos. Las notas bajas en asignaturas no relacionadas es mejor omitirlas que justificarlas."),
        ],
        "fr": [
            ("Quelle est la différence entre un CV et un résumé pour les candidatures universitaires ?",
             "Dans le contexte des candidatures universitaires, les termes sont parfois utilisés de manière interchangeable mais diffèrent selon les conventions nationales. Un CV (Curriculum Vitae) est le terme standard au Royaume-Uni, en Europe, en Australie et dans la majeure partie de l'Asie — il peut faire 1 à 2 pages pour les étudiants en licence et couvre entièrement le parcours académique. Un résumé est le terme standard aux États-Unis et au Canada — généralement 1 page et plus axé sur les compétences. Pour les candidatures universitaires internationales, suivez la convention du pays ciblé : les universités britanniques, européennes et australiennes attendent un CV ; les candidats américains et canadiens soumettent généralement un résumé d'activités."),
            ("Dois-je lister toutes mes matières scolaires sur un CV en anglais pour une candidature universitaire ?",
             "Non — n'incluez que les résultats solides et pertinents. Incluez votre qualification globale (score IB, résultats du baccalauréat ou notes de l'examen national), les notes obtenues et toute matière directement pertinente pour le cursus que vous visez. Si vos résultats sont inégaux, concentrez-vous sur les matières où vous avez le mieux réussi et qui sont pertinentes pour votre programme. N'énumérez toutes les matières que si les résultats sont uniformément bons. Les mauvaises notes dans des matières sans rapport sont mieux laissées de côté que justifiées."),
        ],
        "ru": [
            ("В чём разница между CV и резюме при поступлении в университет?",
             "В контексте поступления в университет эти термины иногда используются как синонимы, но различаются по национальным стандартам. CV (Curriculum Vitae) — стандартный термин в Великобритании, Европе, Австралии и большей части Азии: для студентов бакалавриата он составляет 1–2 страницы и полностью охватывает академический путь. Résumé — стандарт в США и Канаде: обычно 1 страница с акцентом на навыки. При подаче документов в зарубежные университеты следуйте стандарту страны назначения: университеты Великобритании, ЕС и Австралии ожидают CV; американские и канадские соискатели, как правило, предоставляют résumé с перечнем активностей."),
            ("Нужно ли перечислять все школьные предметы в англоязычном CV для поступления в университет?",
             "Нет — указывайте только сильные и релевантные результаты. Включите общую квалификацию (балл IB, результаты A-Level или оценки национального экзамена), достигнутые отметки и предметы, непосредственно связанные с выбранной специальностью. Если результаты неоднородны, сосредоточьтесь на предметах с лучшими оценками, релевантных вашей программе. Перечисляйте все предметы только при равномерно высоких результатах. Слабые оценки по несвязанным предметам лучше опустить — приёмные комиссии делают более негативные выводы из указанного слабого результата, чем из отсутствующего."),
        ],
        "tr": [
            ("Üniversite başvuruları için CV ile özgeçmiş arasındaki fark nedir?",
             "Üniversite başvuruları bağlamında terimler bazen birbirinin yerine kullanılsa da ülke kuralına göre farklılık gösterir. CV (Curriculum Vitae), Birleşik Krallık, Avrupa, Avustralya ve Asya'nın büyük bölümünde standart terimdir — lisans öğrencileri için 1–2 sayfa olabilir ve akademik geçmişi eksiksiz kapsar. Özgeçmiş (résumé), ABD ve Kanada standardıdır — genellikle 1 sayfa ve daha beceri odaklıdır. Uluslararası üniversite başvuruları için başvurduğunuz ülkenin kuralına uyun: Birleşik Krallık, AB ve Avustralya üniversiteleri CV bekler; ABD ve Kanada başvurucuları genellikle aktivite özgeçmişi sunar."),
            ("Üniversite başvurusu için İngilizce CV'de tüm okul derslerimi listemeli miyim?",
             "Hayır — yalnızca güçlü ve ilgili sonuçları ekleyin. Genel nitelendirmenizi (IB puanı, A-Level sonuçları veya ulusal diploma sınav notları), elde edilen notları ve başvurduğunuz dereceyle doğrudan ilgili dersleri ekleyin. Sonuçlarınız karışıksa, en iyi performans gösterdiğiniz ve programınızla ilgili derslere odaklanın. Tüm dersleri yalnızca sonuçlar eşit biçimde güçlüyse listeleyin. İlgisiz derslerdeki düşük notları listelememek, gerekçelendirmeye çalışmaktan daha iyidir."),
        ],
        "ar": [
            ("ما الفرق بين السيرة الذاتية (CV) والملف الشخصي (résumé) لطلبات الالتحاق بالجامعة؟",
             "في سياق طلبات الالتحاق بالجامعة، تُستخدم المصطلحان أحياناً بالتبادل لكنهما يختلفان حسب الاصطلاح الوطني. CV (Curriculum Vitae) هو المصطلح المعياري في المملكة المتحدة وأوروبا وأستراليا ومعظم آسيا — قد يمتد من صفحة إلى صفحتين لطلاب البكالوريوس ويغطي السيرة الأكاديمية كاملة. Résumé هو المصطلح المعياري في الولايات المتحدة وكندا — عادةً صفحة واحدة وأكثر تركيزاً على المهارات. لطلبات الجامعات الدولية، اتبع الاصطلاح المعمول به في البلد الذي تتقدم إليه."),
            ("هل يجب أن أُدرج جميع مواد مدرستي في سيرتي الذاتية الإنجليزية لطلب الجامعة؟",
             "لا — أدرج فقط النتائج القوية والذات الصلة. أدرج مؤهلك العام (درجة IB أو نتائج A-Level أو درجات امتحان الشهادة الوطنية)، والدرجات المحققة، وأي مواد ذات صلة مباشرة بالدرجة العلمية التي تتقدم لها. إذا كانت نتائجك متفاوتة، ركّز على المواد التي أديت فيها بشكل أفضل والتي ترتبط ببرنامجك. أدرج جميع المواد فقط إذا كانت النتائج قوية بشكل موحّد. الدرجات الضعيفة في مواد غير ذات صلة يُفضّل تركها دون ذكر."),
        ],
        "cn": [
            ("大学申请中CV与简历（résumé）有什么区别？",
             "在大学申请的语境中，这两个词有时可互换使用，但因国家惯例而有所不同。CV（Curriculum Vitae）是英国、欧洲、澳大利亚及亚洲大部分地区的标准术语——本科生版本通常1–2页，全面涵盖学术经历。Résumé是美国和加拿大的标准术语——通常1页，更侧重技能。申请国际大学时，请遵循目标国家的惯例：英国、欧盟和澳大利亚大学期待CV；美国和加拿大申请者通常只提交活动简历。"),
            ("英文大学申请简历是否需要列出所有学科成绩？",
             "不需要——只列出优秀且相关的成绩。写明总体资质（IB分数、A-Level成绩或全国高考成绩）、获得的分数，以及与申请专业直接相关的科目。若成绩参差不齐，重点突出表现最好且与专业相关的科目。只有成绩全面优秀时才列出所有科目。不相关科目的低分不写比解释它更好——招生委员会从列出的弱成绩中得出的负面印象，远多于从未提及的成绩。"),
        ],
    },

    "what-is-an-internship-and-how-to-get-one": {
        "en": [
            ("How long does a typical internship last?",
             "Most internships run between 4 weeks and 6 months. Summer internships at large companies typically run 8–12 weeks. Short placements at startups or during school holidays can be as brief as 2–4 weeks. Graduate internships that may convert to full-time roles typically run 6–12 months. The length matters less than the quality: a 6-week placement with defined deliverables and a written reference letter is more valuable for future applications than a 3-month placement with vague responsibilities and no formal output."),
            ("Should internships be paid or unpaid?",
             "In most countries, internships involving supervised work for a commercial organisation must be paid by law. Unpaid internships for companies are illegal in the UK, Australia, and many EU jurisdictions if the intern performs work that benefits the company. Unpaid arrangements for charities and non-profits are typically legal. The practical advice for students: apply to paid internships first; treat structured fellowship programmes as a separate category; and always confirm the legal position in your country before accepting an unpaid placement with a commercial organisation."),
        ],
        "es": [
            ("¿Cuánto dura normalmente una práctica?",
             "La mayoría de las prácticas duran entre 4 semanas y 6 meses. Las prácticas de verano en grandes empresas suelen durar 8–12 semanas. Las estancias breves en startups o durante las vacaciones escolares pueden ser tan cortas como 2–4 semanas. Las prácticas para graduados que pueden convertirse en empleo fijo suelen durar 6–12 meses. La duración importa menos que la calidad: una práctica de 6 semanas con entregables definidos y una carta de referencia escrita es más valiosa que una de 3 meses con responsabilidades difusas y sin resultado formal."),
            ("¿Deben ser las prácticas remuneradas o no remuneradas?",
             "En la mayoría de los países, las prácticas que implican trabajo supervisado para una organización comercial deben ser remuneradas por ley. Las prácticas no remuneradas en empresas son ilegales en el Reino Unido, Australia y muchas jurisdicciones de la UE si el practicante realiza trabajo que beneficia a la empresa. Los acuerdos no remunerados para organizaciones benéficas y sin ánimo de lucro son generalmente legales. El consejo práctico: solicita primero prácticas remuneradas y verifica siempre la situación legal en tu país antes de aceptar una práctica no remunerada con una organización comercial."),
        ],
        "fr": [
            ("Combien de temps dure généralement un stage ?",
             "La plupart des stages durent entre 4 semaines et 6 mois. Les stages d'été dans les grandes entreprises durent généralement 8 à 12 semaines. Les courtes immersions en startups ou pendant les vacances scolaires peuvent être aussi brèves que 2 à 4 semaines. Les stages de diplômés pouvant déboucher sur un emploi permanent durent généralement 6 à 12 mois. La durée importe moins que la qualité : un stage de 6 semaines avec des livrables définis et une lettre de référence écrite est plus valorisant qu'un stage de 3 mois aux responsabilités vagues et sans résultat formel."),
            ("Un stage doit-il être rémunéré ou non ?",
             "Dans la plupart des pays, les stages impliquant un travail supervisé pour une organisation commerciale doivent être rémunérés par la loi. Les stages non rémunérés en entreprise sont illégaux au Royaume-Uni, en Australie et dans de nombreuses juridictions de l'UE si le stagiaire effectue un travail qui bénéficie à l'entreprise. Les arrangements non rémunérés pour des associations à but non lucratif sont généralement légaux. Le conseil pratique : postulez d'abord à des stages rémunérés et vérifiez toujours la situation juridique dans votre pays avant d'accepter un stage non rémunéré auprès d'une organisation commerciale."),
        ],
        "ru": [
            ("Как долго обычно длится стажировка?",
             "Большинство стажировок длятся от 4 недель до 6 месяцев. Летние стажировки в крупных компаниях обычно занимают 8–12 недель. Краткосрочные практики в стартапах или во время школьных каникул могут быть всего 2–4 недели. Стажировки для выпускников с возможным переходом в штат обычно длятся 6–12 месяцев. Продолжительность важна меньше, чем качество: 6-недельная стажировка с чёткими задачами и рекомендательным письмом ценнее для будущих заявок, чем 3-месячная практика с размытыми обязанностями и без формальных результатов."),
            ("Должна ли стажировка быть оплачиваемой или нет?",
             "В большинстве стран стажировки, предполагающие контролируемую работу на коммерческую организацию, должны оплачиваться по закону. Неоплачиваемые стажировки в компаниях незаконны в Великобритании, Австралии и многих юрисдикциях ЕС, если стажёр выполняет работу, приносящую пользу компании. Безвозмездное участие в некоммерческих организациях, как правило, законно. Практический совет: сначала подавайте заявки на оплачиваемые стажировки и всегда уточняйте правовую ситуацию в своей стране, прежде чем принимать неоплачиваемую должность в коммерческой организации."),
        ],
        "tr": [
            ("Tipik bir staj ne kadar sürer?",
             "Çoğu staj 4 hafta ile 6 ay arasında sürer. Büyük şirketlerdeki yaz stajları genellikle 8–12 hafta sürer. Startup'lardaki veya okul tatillerindeki kısa yerleştirmeler 2–4 hafta kadar kısa olabilir. Tam zamanlı rollere dönüşebilecek mezun stajları genellikle 6–12 ay sürer. Süre, kaliteden daha az önemlidir: tanımlanmış çıktılar ve yazılı referans mektubuyla 6 haftalık bir staj, belirsiz sorumluluklara sahip 3 aylık bir stajdan gelecekteki başvurular için daha değerlidir."),
            ("Stajlar ücretli mi yoksa ücretsiz mi olmalıdır?",
             "Çoğu ülkede, ticari bir kuruluş için denetimli çalışmayı içeren stajların yasal olarak ücretli olması gerekir. Birleşik Krallık, Avustralya ve birçok AB yargı bölgesinde stajyer şirketin yararına iş yaparsa ücretsiz stajlar yasadışıdır. Hayır kurumları ve kar amacı gütmeyen kuruluşlar için ücretsiz düzenlemeler genellikle yasal kabul edilir. Öğrenciler için pratik tavsiye: önce ücretli stajlara başvurun ve ticari bir kuruluşla ücretsiz bir yerleştirme kabul etmeden önce ülkenizdeki yasal durumu her zaman onaylayın."),
        ],
        "ar": [
            ("كم يستمر التدريب النموذجي عادةً؟",
             "تتراوح معظم فترات التدريب بين 4 أسابيع و6 أشهر. تستمر التدريبات الصيفية في الشركات الكبرى عادةً 8–12 أسبوعاً. يمكن أن تكون الإقامات القصيرة في الشركات الناشئة أو خلال عطلات المدرسة قصيرة تصل إلى 2–4 أسابيع. تستمر تدريبات الخريجين التي قد تتحول إلى وظائف دائمة عادةً 6–12 شهراً. المدة أقل أهمية من الجودة: تدريب لمدة 6 أسابيع مع مخرجات محددة وخطاب مرجعي مكتوب أكثر قيمة من تدريب لمدة 3 أشهر ذي مسؤوليات مبهمة وبدون مخرج رسمي."),
            ("هل يجب أن يكون التدريب مدفوعاً أم غير مدفوع؟",
             "في معظم البلدان، يجب أن تكون فترات التدريب التي تتضمن عملاً خاضعاً للإشراف لمنظمة تجارية مدفوعة بموجب القانون. فترات التدريب غير المدفوعة في الشركات غير قانونية في المملكة المتحدة وأستراليا وكثير من الولايات القضائية الأوروبية إذا كان المتدرب يؤدي عملاً يعود بالنفع على الشركة. الترتيبات غير المدفوعة للجمعيات غير الربحية مشروعة عموماً. النصيحة العملية: تقدّم أولاً للتدريبات المدفوعة وتحقق دائماً من الوضع القانوني في بلدك قبل قبول مكان تدريب غير مدفوع مع منظمة تجارية."),
        ],
        "cn": [
            ("一般实习通常持续多长时间？",
             "大多数实习持续4周至6个月。大型公司的暑期实习通常为8–12周；创业公司或假期中的短期实习可短至2–4周；有可能转正的应届生实习通常持续6–12个月。时长不如质量重要：一段有明确任务和书面推荐信的6周实习，比一段职责模糊、没有正式成果的3个月实习更有价值。"),
            ("实习应该是有薪还是无薪？",
             "在大多数国家，涉及对商业机构进行有督导工作的实习依法必须付薪。若实习生的工作使公司受益，英国、澳大利亚及许多欧盟司法管辖区的无薪实习均为违法。面向非营利组织的无薪安排通常合法。对学生的实际建议：优先申请有薪实习，并在接受任何商业机构的无薪岗位前，务必确认所在国家的法律状况。"),
        ],
    },
}


def patch_file(fp: Path, faqs: list) -> bool:
    content = fp.read_text("utf-8")
    q1, a1 = faqs[0]
    q2, a2 = faqs[1]

    # ── 1. JSON-LD FAQPage patch ──────────────────────────────────────────────
    # Find the FAQPage block
    faq_start = content.find('"@type": "FAQPage"')
    if faq_start == -1:
        return False
    script_end = content.find('</script>', faq_start)

    faq_block = content[faq_start:script_end]

    # Find position of last acceptedAnswer in block (last FAQ item)
    last_aa = faq_block.rfind('"acceptedAnswer"')
    if last_aa == -1:
        return False
    item_close = faq_block.find('\n      }', last_aa)
    if item_close == -1:
        return False
    # Absolute position: script_end points to </script>, but faq_start is relative
    abs_item_close = faq_start + item_close + len('\n      }')

    # Verify next is `\n    ]`
    if content[abs_item_close:abs_item_close + 6] != '\n    ]':
        print(f"  WARN: unexpected after last FAQ item in {fp.name}")
        return False

    new_json = (
        f',\n'
        f'      {{\n'
        f'        "@type": "Question",\n'
        f'        "name": "{q1}",\n'
        f'        "acceptedAnswer": {{ "@type": "Answer", "text": "{a1}" }}\n'
        f'      }},\n'
        f'      {{\n'
        f'        "@type": "Question",\n'
        f'        "name": "{q2}",\n'
        f'        "acceptedAnswer": {{ "@type": "Answer", "text": "{a2}" }}\n'
        f'      }}'
    )
    content = content[:abs_item_close] + new_json + content[abs_item_close:]

    # ── 2. HTML FAQ section patch ─────────────────────────────────────────────
    # Pattern A: simple h3/p FAQ items ending before article-cta
    html_anchor = '  </div>\n\n  <div class="article-cta">'
    idx = content.find(html_anchor)
    if idx != -1:
        new_html = (
            f'    <div class="faq-item">\n'
            f'      <h3>{q1}</h3>\n'
            f'      <p>{a1}</p>\n'
            f'    </div>\n'
            f'    <div class="faq-item">\n'
            f'      <h3>{q2}</h3>\n'
            f'      <p>{a2}</p>\n'
            f'    </div>\n'
        )
        content = content[:idx] + new_html + content[idx:]
    else:
        # Pattern B: accordion FAQ items ending before related-section
        html_anchor2 = '    </div>\n\n    <div class="related-section">'
        idx = content.find(html_anchor2)
        if idx == -1:
            print(f"  WARN: no faq-section closing anchor found in {fp.name}")
            return False
        new_html = (
            f'\n      <div class="faq-item">\n'
            f'        <button class="faq-q">\n'
            f'          <span class="faq-q-text">{q1}</span>\n'
            f'          <span class="faq-icon">+</span>\n'
            f'        </button>\n'
            f'        <div class="faq-a"><div class="faq-a-inner">{a1}</div></div>\n'
            f'      </div>\n'
            f'\n      <div class="faq-item">\n'
            f'        <button class="faq-q">\n'
            f'          <span class="faq-q-text">{q2}</span>\n'
            f'          <span class="faq-icon">+</span>\n'
            f'        </button>\n'
            f'        <div class="faq-a"><div class="faq-a-inner">{a2}</div></div>\n'
            f'      </div>\n'
        )
        content = content[:idx] + new_html + content[idx:]

    fp.write_text(content, "utf-8")
    return True


changes = 0
for article, locales in NEW_FAQS.items():
    for locale, faqs in locales.items():
        fp = BASE / locale / "insights" / f"{article}.html"
        if not fp.exists():
            print(f"SKIP (missing): {locale}/{article}.html")
            continue
        if patch_file(fp, faqs):
            print(f"[FAQ+2] {locale}/insights/{article}.html")
            changes += 1
        else:
            print(f"ERROR:  {locale}/insights/{article}.html")

print(f"\nDone — {changes} files updated.")
