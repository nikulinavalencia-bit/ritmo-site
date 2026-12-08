# -*- coding: utf-8 -*-
"""Состав и тексты отдельных страниц."""
from content import L, UI, WEB, CONTROL, AI, DATA, CONNECT, TIME, FORM, OPS_DESC, DOCS_DESC


def P(nav, desc):
    title = tuple("%s — RITMO" % n for n in nav)
    return dict(nav=nav, title=title, desc=desc)


PAGES = {
    "index": dict(
        nav=L("Inicio", "Home", "Главная", "Головна"),
        title=L("RITMO — automatización, CRM, ERP, agentes IA y webs", "RITMO — automation, CRM, ERP, AI agents and websites",
                "RITMO — автоматизация, CRM, ERP, AI-агенты и сайты", "RITMO — автоматизація, CRM, ERP, AI-агенти та сайти"),
        desc=L("Soluciones digitales a medida: CRM, ERP, agentes IA, analítica, integraciones y webs. Valencia, España.",
               "Custom digital solutions: CRM, ERP, AI agents, analytics, integrations and websites. Valencia, Spain.",
               "Индивидуальные цифровые решения: CRM, ERP, AI-агенты, аналитика, интеграции и сайты. Валенсия, Испания.",
               "Індивідуальні цифрові рішення: CRM, ERP, AI-агенти, аналітика, інтеграції та сайти. Валенсія, Іспанія.")),
    "solutions": P(L("Todas las soluciones", "All solutions", "Все решения", "Усі рішення"),
                   L("Todo lo que desarrolla RITMO.", "Everything RITMO builds.", "Всё, что разрабатывает RITMO.", "Усе, що розробляє RITMO.")),
    "websites": P(L("Desarrollo web", "Website development", "Разработка сайтов", "Розробка сайтів"), WEB["p"]),
    "crm": P(L("CRM", "CRM", "CRM", "CRM"),
             L("CRM a medida: solicitudes, clientes y ventas en un solo lugar.", "Custom CRM: leads, clients and sales in one place.", "Индивидуальная CRM: заявки, клиенты и продажи в одном месте.", "Індивідуальна CRM: заявки, клієнти та продажі в одному місці.")),
    "erp": P(L("ERP", "ERP", "ERP", "ERP"),
             L("ERP a medida: finanzas, compras, almacén, personal e informes.", "Custom ERP: finance, purchasing, stock, staff and reporting.", "Индивидуальная ERP: финансы, закупки, склад, персонал и отчётность.", "Індивідуальна ERP: фінанси, закупівлі, склад, персонал і звітність.")),
    "ai-office": P(L("AI Office", "AI Office", "AI Office", "AI Office"), AI["p"]),
    "ai-agents": P(L("Agentes IA", "AI agents", "AI-агенты", "AI-агенти"),
                   L("Agentes IA para tareas concretas, con control de una persona.", "AI agents for specific tasks, under human control.", "AI-агенты для конкретных задач под контролем человека.", "AI-агенти для конкретних задач під контролем людини.")),
    "analytics": P(L("Analítica", "Analytics", "Аналитика", "Аналітика"), DATA["p"]),
    "finance": P(L("Módulos financieros", "Finance modules", "Финансовые модули", "Фінансові модулі"),
                 L("Presupuesto, caja, pagos, conciliación y plan-real.", "Budget, cash, payments, reconciliation and plan vs actual.", "Бюджет, касса, платежи, сверка и план-факт.", "Бюджет, каса, платежі, звірка та план-факт.")),
    "integrations": P(L("Integraciones", "Integrations", "Интеграции", "Інтеграції"), CONNECT["p"]),
    "automation": P(L("Automatización", "Automation", "Автоматизация", "Автоматизація"),
                    L("Quitamos la rutina de documentos, avisos y traspaso de datos.", "We remove routine from documents, reminders and data transfer.", "Убираем рутину с документами, напоминаниями и переносом данных.", "Прибираємо рутину з документами, нагадуваннями та перенесенням даних.")),
    "ops": P(L("RITMO OPS", "RITMO OPS", "RITMO OPS", "RITMO OPS"),
             L("Carga inteligente y procesamiento automático de albaranes para restaurantes.", "Smart intake and automated processing of delivery notes for restaurants.", "Интеллектуальная загрузка и автоматизированная обработка накладных для ресторанного бизнеса.", "Інтелектуальне завантаження та автоматизована обробка накладних для ресторанного бізнесу.")),
    "docs": P(L("RITMO DOCS", "RITMO DOCS", "RITMO DOCS", "RITMO DOCS"), DOCS_DESC),
    "cases": P(L("Casos", "Cases", "Кейсы", "Кейси"),
               L("Proyectos realizados, sin cifras inventadas.", "Delivered work, with no invented figures.", "Реализованные проекты без выдуманных показателей.", "Реалізовані проєкти без вигаданих показників.")),
    "about": P(L("Nosotros", "About us", "О компании", "Про компанію"),
               L("RITMO es una empresa tecnológica de Valencia que crea soluciones digitales a medida.", "RITMO is a Valencia technology company building custom digital solutions.", "RITMO — технологическая компания из Валенсии, создающая индивидуальные цифровые решения.", "RITMO — технологічна компанія з Валенсії, що створює індивідуальні цифрові рішення.")),
    "contacts": P(L("Contacto", "Contact", "Контакты", "Контакти"), UI["discuss"]),
    "privacidad": P(UI["privacy"], UI["privacy"]),
    "legal": P(UI["legal"], UI["legal"]),
}

# ---------- «колонки» услуг: (заголовок, текст) ----------
C = {}
C["websites"] = [
    (L("Diseño propio", "Original design", "Свой дизайн", "Власний дизайн"), L("Composición pensada para tu marca, no una plantilla.", "A composition made for your brand, not a template.", "Композиция под ваш бренд, а не шаблон.", "Композиція під ваш бренд, а не шаблон.")),
    (L("Varios idiomas y SEO", "Languages and SEO", "Языки и SEO", "Мови та SEO"), L("Estructura preparada para buscadores y varios mercados.", "Structure ready for search engines and several markets.", "Структура, готовая к поиску и нескольким рынкам.", "Структура, готова до пошуку та кількох ринків.")),
    (L("Conectada al negocio", "Wired into the business", "Связь с процессами", "Зв’язок з процесами"), L("Solicitudes, reservas y pedidos van a tu sistema.", "Leads, bookings and orders go into your system.", "Заявки, брони и заказы попадают в вашу систему.", "Заявки, бронювання та замовлення потрапляють у вашу систему.")),
]
C["crm"] = [
    (L("Todas las solicitudes", "Every lead", "Все заявки", "Усі заявки"), L("Web, mensajería y correo en una sola cola.", "Web, messengers and email in one queue.", "Сайт, мессенджеры и почта в одной очереди.", "Сайт, месенджери та пошта в одній черзі.")),
    (L("Embudo a tu manera", "Your own pipeline", "Ваша воронка", "Ваша воронка"), L("Etapas, campos y permisos según cómo vendes.", "Stages, fields and permissions that match how you sell.", "Этапы, поля и права доступа под то, как вы продаёте.", "Етапи, поля та права доступу під те, як ви продаєте.")),
    (L("Nada se olvida", "Nothing forgotten", "Ничего не теряется", "Нічого не губиться"), L("Tareas, recordatorios e historial de cada cliente.", "Tasks, reminders and each client’s history.", "Задачи, напоминания и история по каждому клиенту.", "Задачі, нагадування та історія по кожному клієнту.")),
]
C["erp"] = [
    (L("Un solo sistema", "One system", "Одна система", "Одна система"), L("Finanzas, compras, almacén, personal y producción.", "Finance, purchasing, stock, staff and production.", "Финансы, закупки, склад, персонал и производство.", "Фінанси, закупівлі, склад, персонал і виробництво.")),
    (L("Roles y accesos", "Roles and access", "Роли и доступы", "Ролі та доступи"), L("Cada persona ve lo que necesita para su trabajo.", "Everyone sees what their job requires.", "Каждый видит то, что нужно для его работы.", "Кожен бачить те, що потрібно для його роботи.")),
    (L("Crece por módulos", "Grows by modules", "Растёт модулями", "Росте модулями"), L("Empezamos por lo que más duele y ampliamos.", "We start with the biggest pain and expand.", "Начинаем с самого болезненного и расширяем.", "Починаємо з найболючішого та розширюємо.")),
]
C["ai-agents"] = [
    (L("Tarea concreta", "A concrete task", "Конкретная задача", "Конкретна задача"), L("Cada agente responde de un trabajo definido.", "Each agent owns a defined job.", "Каждый агент отвечает за определённую работу.", "Кожен агент відповідає за визначену роботу.")),
    (L("Tus datos, tus reglas", "Your data, your rules", "Ваши данные и правила", "Ваші дані та правила"), L("Acceso limitado a lo necesario.", "Access limited to what is needed.", "Доступ только к необходимому.", "Доступ лише до необхідного.")),
    (L("Persona al mando", "Human in charge", "Решает человек", "Вирішує людина"), L("Las acciones externas se confirman.", "External actions require confirmation.", "Внешние действия — только с подтверждением.", "Зовнішні дії — лише з підтвердженням.")),
]
C["finance"] = [
    (L("Presupuesto y plan-real", "Budget and plan vs actual", "Бюджет и план-факт", "Бюджет і план-факт"), L("Desviaciones visibles a tiempo.", "Deviations visible in time.", "Отклонения видны вовремя.", "Відхилення видно вчасно.")),
    (L("Caja y bancos", "Cash and banks", "Касса и банки", "Каса та банки"), L("Movimientos, calendario de pagos y conciliación.", "Transactions, payment calendar and reconciliation.", "Движения, платёжный календарь и сверка.", "Рухи, платіжний календар і звірка.")),
    (L("Informes de gestión", "Management reports", "Управленческие отчёты", "Управлінські звіти"), L("P&L, flujo de caja y vista consolidada.", "P&L, cash flow and a consolidated view.", "P&L, движение денег и консолидация.", "P&L, рух коштів і консолідація.")),
]
C["automation"] = [
    (L("Documentos", "Documents", "Документы", "Документи"), L("Lectura, comprobación y envío al sistema contable.", "Reading, checking and posting to your accounting system.", "Распознавание, проверка и передача в учётную систему.", "Розпізнавання, перевірка та передача в облікову систему.")),
    (L("Avisos y tareas", "Reminders and tasks", "Напоминания и задачи", "Нагадування та задачі"), L("El sistema recuerda plazos y reparte tareas.", "The system remembers deadlines and assigns tasks.", "Система помнит сроки и распределяет задачи.", "Система пам’ятає терміни та розподіляє задачі.")),
    (L("Mensajería", "Messengers", "Мессенджеры", "Месенджери"), L("Bots que reciben datos donde ya trabaja el equipo.", "Bots that take data where your team already works.", "Боты принимают данные там, где команда уже работает.", "Боти приймають дані там, де команда вже працює.")),
]
STEPS = [
    (L("Diagnóstico", "Discovery", "Разбор процессов", "Розбір процесів"), L("Vemos cómo trabajáis hoy.", "We see how you work today.", "Смотрим, как вы работаете сейчас.", "Дивимося, як ви працюєте зараз.")),
    (L("Plan y presupuesto", "Plan and quote", "План и смета", "План і кошторис"), L("Acordamos alcance, plazo y costes externos.", "We agree scope, timing and external costs.", "Согласуем объём, сроки и внешние расходы.", "Погоджуємо обсяг, терміни та зовнішні витрати.")),
    (L("Desarrollo por etapas", "Staged development", "Разработка этапами", "Розробка етапами"), L("Cada etapa se enseña y se prueba.", "Each stage is shown and tested.", "Каждый этап показываем и проверяем.", "Кожен етап показуємо та перевіряємо.")),
    (L("Lanzamiento y soporte", "Launch and support", "Запуск и поддержка", "Запуск і підтримка"), L("Formamos al equipo y acompañamos.", "We train the team and stay on.", "Обучаем команду и сопровождаем.", "Навчаємо команду та супроводжуємо.")),
]


def topline(m, page, giant, art="laptop", h=None):
    meta = PAGES[page]
    return m.phead(giant, h or m.t(meta["nav"]), m.t(meta["desc"]), art,
                   m.btn_lead(m.t(UI["consult"]), topic=page))


def render(m, page):
    t = m.t
    if page == "index":
        return m.hero() + m.sec_web() + m.sec_control() + m.sec_ai() + m.sec_data() + m.sec_connect() + m.sec_time()
    if page == "solutions":
        from content import DIRS
        icon = {"websites": "layers", "crm": "grid", "erp": "grid", "ai-office": "spark", "ai-agents": "spark", "analytics": "bars", "finance": "coins", "integrations": "puzzle", "automation": "puzzle"}
        rows = "".join('<li><a class="rise" href="%s">%s<h2>%s</h2><p>%s</p><span aria-hidden="true">→</span></a></li>' % (
            m.url(p), m.ICONS[icon[p]], t(PAGES[p]["nav"]), t(PAGES[p]["desc"])) for p in m.SOL_PAGES)
        return (topline(m, page, "SOLUTIONS", "office") + '<section class="sec"><div class="wrap"><ul class="list-links">%s</ul></div></section>' % rows
                + m.cols(STEPS) + m.cta())
    if page == "websites":
        return topline(m, page, "WEB") + m.sec_web(False) + m.cols(C[page]) + m.cta(page)
    if page == "crm":
        return topline(m, page, "CRM") + m.cols(C[page]) + m.sec_control(False) + m.cta(page)
    if page == "erp":
        return topline(m, page, "ERP") + m.sec_control(False) + m.cols(C[page]) + m.cta(page)
    if page == "ai-office":
        return topline(m, page, "AI OFFICE", "office") + m.sec_ai(False) + m.cta(page)
    if page == "ai-agents":
        return topline(m, page, "AI AGENTS", "office") + m.cols(C[page]) + m.sec_ai(False) + m.cta(page)
    if page == "analytics":
        return topline(m, page, "ANALYTICS") + m.sec_data(False) + m.cta(page)
    if page == "finance":
        return topline(m, page, "FINANCE") + m.cols(C[page]) + m.sec_data(False) + m.cta(page)
    if page == "integrations":
        return topline(m, page, "CONNECT") + m.sec_connect(False) + m.cta(page)
    if page == "automation":
        return topline(m, page, "AUTOMATION") + m.cols(C[page]) + m.sec_connect(False) + m.sec_time() + m.cta(page)
    if page == "ops":
        return ops(m)
    if page == "docs":
        return docs(m)
    if page == "cases":
        return cases(m)
    if page == "about":
        return about(m)
    if page == "contacts":
        return contacts(m)
    if page == "privacidad":
        return legal_page(m, PRIVACY)
    return legal_page(m, LEGAL)


OPS_FEATURES = L(["Carga de albaranes", "OCR", "Reconocimiento de documentos", "Procesado de líneas de producto", "Integración con sistemas contables", "Menos tecleo manual"],
                 ["Delivery-note upload", "OCR", "Document recognition", "Product line processing", "Accounting system integration", "No more manual entry"],
                 ["Загрузка накладных", "OCR", "Распознавание документов", "Обработка товарных позиций", "Интеграция с учётными системами", "Автоматизация ручного ввода"],
                 ["Завантаження накладних", "OCR", "Розпізнавання документів", "Обробка товарних позицій", "Інтеграція з обліковими системами", "Автоматизація ручного введення"])
OPS_PRICE = L("Desde 249 €/mes · hasta 1000 albaranes al mes", "From €249/month · up to 1,000 delivery notes a month", "От 249 €/месяц · до 1000 накладных в месяц", "Від 249 €/місяць · до 1000 накладних на місяць")
ALT_SHOT = L("Pantalla de RITMO OPS con datos de demostración", "RITMO OPS screen with demo data", "Экран RITMO OPS с демонстрационными данными", "Екран RITMO OPS з демонстраційними даними")


def shot(m, name):
    return '<img class="shot" src="/%s.png" width="2400" height="1400" loading="lazy" alt="%s">' % (name, m.t(ALT_SHOT))


def ops(m):
    t = m.t
    actions = '<a class="btn btn-cta" href="%s">%s →</a>%s' % (m.APP_URL, t(UI["open_ops"]), m.btn_lead(t(UI["consult"]), "btn btn-line", "ops"))
    head = m.phead("RITMO OPS", "RITMO OPS", t(PAGES["ops"]["desc"]), "laptop", actions)
    block = m.section("INVOICES", "<h2>%s</h2>%s<p class='note'>Syrve</p>" % (t(OPS_PRICE), m.ul(t(OPS_FEATURES))), shot(m, "shot-factura"))
    more = m.section("STOCK", "<h2>%s</h2><p class='lead'>%s</p>" % (
        t(L("Cada documento, a la vista", "Every document in view", "Каждый документ на виду", "Кожен документ на видноті")),
        t(L("Estado, importes y lo que falta revisar. El equipo confirma y el documento llega al sistema.", "Status, amounts and what still needs review. Your team confirms and the document goes to the system.",
            "Статус, суммы и то, что нужно проверить. Команда подтверждает — документ уходит в учётную систему.", "Статус, суми та те, що треба перевірити. Команда підтверджує — документ іде в облікову систему."))),
        shot(m, "shot-lista"), flip=True, alt=True)
    return head + block + more + m.cta("ops")


def docs(m):
    t = m.t
    features = L(["Facturas electrónicas", "Preparación para los requisitos VERI*FACTU", "Área para gestorías", "Área para autónomos", "Gestión de empresas", "Flujo documental", "Gestión de suscripciones"],
                 ["Electronic invoices", "Work towards VERI*FACTU requirements", "Portal for gestorías", "Portal for autónomos", "Company management", "Document flow", "Subscription management"],
                 ["Электронные счета", "Подготовка к требованиям VERI*FACTU", "Личные кабинеты gestorías", "Личные кабинеты autónomos", "Управление компаниями", "Документооборот", "Управление подписками"],
                 ["Електронні рахунки", "Підготовка до вимог VERI*FACTU", "Особисті кабінети gestorías", "Особисті кабінети autónomos", "Управління компаніями", "Документообіг", "Управління підписками"])
    status = L("Producto en desarrollo. Funciones planificadas; todavía no declaramos conformidad con VERI*FACTU. Precio orientativo: desde 149 €/mes.",
               "Product in development. Planned features; we do not yet claim VERI*FACTU compliance. Indicative price: from €149/month.",
               "Продукт в разработке. Это планируемые функции; о соответствии VERI*FACTU пока не заявляем. Предварительная цена: от 149 €/месяц.",
               "Продукт у розробці. Це заплановані функції; про відповідність VERI*FACTU поки не заявляємо. Попередня ціна: від 149 €/місяць.")
    head = m.phead("RITMO DOCS", 'RITMO DOCS <span class="soon" style="vertical-align:middle">%s</span>' % t(UI["soon"]), t(DOCS_DESC), "laptop",
                   m.btn_lead(t(UI["preorder"]), topic="docs"))
    return head + '<section class="sec"><div class="wrap"><p class="lead">%s</p>%s</div></section>' % (t(status), m.ul(t(features))) + m.cta("docs")


def cases(m):
    t = m.t
    dl = [
        (L("Tarea", "Task", "Задача", "Задача"), L("Los albaranes se tecleaban a mano en el sistema contable.", "Delivery notes were typed into the accounting system by hand.", "Накладные вручную переносили в учётную систему.", "Накладні вручну переносили в облікову систему.")),
        (L("Solución", "Solution", "Решение", "Рішення"), L("Producto propio RITMO OPS: foto o PDF, lectura, revisión y envío.", "Our own product RITMO OPS: photo or PDF, reading, review and posting.", "Собственный продукт RITMO OPS: фото или PDF, распознавание, проверка и отправка.", "Власний продукт RITMO OPS: фото або PDF, розпізнавання, перевірка та надсилання.")),
        (L("Funciones", "Features", "Функциональность", "Функціональність"), L("Albaranes, mermas, traspasos entre locales y producción.", "Delivery notes, write-offs, transfers between sites and production.", "Накладные, акты списания, перемещения между точками и производство.", "Накладні, акти списання, переміщення між точками та виробництво.")),
        (L("Integraciones", "Integrations", "Интеграции", "Інтеграції"), L("Syrve, grupos de mensajería.", "Syrve, messenger groups.", "Syrve, группы в мессенджерах.", "Syrve, групи в месенджерах.")),
        (L("Resultados", "Results", "Результаты", "Результати"), L("No publicamos cifras sin confirmación.", "We don’t publish unconfirmed figures.", "Неподтверждённые показатели не публикуем.", "Непідтверджені показники не публікуємо.")),
    ]
    info = "<h2>RITMO OPS</h2><dl>%s</dl>" % "".join("<dt>%s</dt><dd>%s</dd>" % (t(a), t(b)) for a, b in dl)
    later = L("Los proyectos corporativos de clientes son confidenciales. Publicaremos nuevos casos cuando tengamos permiso.",
              "Client corporate projects are confidential. We’ll publish more cases once we have permission.",
              "Корпоративные проекты клиентов конфиденциальны. Новые кейсы появятся после согласования публикации.",
              "Корпоративні проєкти клієнтів конфіденційні. Нові кейси з’являться після погодження публікації.")
    return (topline(m, "cases", "CASES", "office")
            + '<section class="sec"><div class="wrap case"><div class="rise">%s</div><div class="rise">%s<br>%s</div></div></section>' % (info, shot(m, "shot-factura"), shot(m, "shot-traspaso"))
            + '<section class="sec alt"><div class="wrap"><p class="lead">%s</p></div></section>' % t(later) + m.cta())


def about(m):
    t = m.t
    phil = L("Nos quedamos con la operativa. Ajustamos los procesos. Liberamos tu recurso principal: el tiempo. Ahorramos tu dinero.",
             "We take over operations. We set up processes. We free your most valuable resource: time. We save your money.",
             "Забираем операционку. Настраиваем процессы. Освобождаем ваш главный ресурс — время. Экономим ваши деньги.",
             "Забираємо операційку. Налаштовуємо процеси. Звільняємо ваш головний ресурс — час. Економимо ваші гроші.")
    return (topline(m, "about", "ABOUT", "office")
            + '<section class="sec"><div class="giant" aria-hidden="true">RITMO</div><div class="wrap" style="padding-top:90px"><h2 style="max-width:24ch">%s</h2></div></section>' % t(phil)
            + m.cols(STEPS) + m.cta())


def contacts(m):
    t = m.t
    side = ('<div><h2>%s</h2><p class="lead">%s</p><p><a href="mailto:%s">%s</a><br>Valencia, España</p>'
            '<div class="actions"><a class="btn" href="%s" data-chan="telegram">Telegram</a><a class="btn" href="%s" data-chan="whatsapp">WhatsApp</a></div></div>') % (
        t(FORM["title"]), t(UI["discuss"]), m.EMAIL, m.EMAIL, m.url("contacts"), m.url("contacts"))
    return (m.phead("CONTACT", t(PAGES["contacts"]["nav"]), t(UI["discuss"]), "laptop")
            + '<section class="sec"><div class="wrap contact-grid">%s<div class="console">%s</div></div></section>' % (side, m.form("p")))


HOLDER = "[RAZÓN SOCIAL], NIF [NIF], [DIRECCIÓN], Valencia (España). ritmoops@gmail.com"
REVIEW = L("Texto base: debe revisarlo un profesional y completarse con los datos de la empresa.", "Draft text: to be reviewed by a professional and completed with company details.",
           "Базовый текст: его должен проверить юрист, реквизиты компании нужно заполнить.", "Базовий текст: його має перевірити юрист, реквізити компанії треба заповнити.")
H_OWNER = L("Titular", "Owner", "Владелец сайта", "Власник сайту")
PRIVACY = ("privacidad", [
    (H_OWNER, L(HOLDER, HOLDER, HOLDER, HOLDER)),
    (L("Qué datos tratamos", "Data we process", "Какие данные обрабатываем", "Які дані обробляємо"),
     L("De quien nos escribe: nombre, empresa, sector, correo, teléfono y el mensaje, para responder y preparar una demostración. De los clientes del servicio: datos de empresa y facturación, usuarios y los documentos que suben o envían.",
       "From people who contact us: name, company, industry, email, phone and message, to reply and prepare a demo. From service customers: company and billing data, users and the documents they upload or send.",
       "От тех, кто нам пишет: имя, компания, сфера, email, телефон и сообщение — чтобы ответить и подготовить демонстрацию. От клиентов сервиса: данные компании и биллинга, пользователи и загружаемые или отправляемые документы.",
       "Від тих, хто нам пише: ім’я, компанія, сфера, email, телефон і повідомлення — щоб відповісти та підготувати демонстрацію. Від клієнтів сервісу: дані компанії та білінгу, користувачі й документи, які вони завантажують або надсилають.")),
    (L("Base legal y conservación", "Legal basis and retention", "Основание и срок хранения", "Підстава та строк зберігання"),
     L("Consentimiento, medidas precontractuales o ejecución del contrato. Se conservan mientras dura la relación y después el plazo legal aplicable.",
       "Consent, pre-contractual steps or performance of a contract. Kept for the duration of the relationship and then for the applicable legal period.",
       "Согласие, преддоговорные действия или исполнение договора. Данные хранятся, пока длятся отношения, и далее установленный законом срок.",
       "Згода, переддоговірні дії або виконання договору. Дані зберігаються, поки тривають відносини, і далі встановлений законом строк.")),
    (L("Dónde se guardan y quién accede", "Storage and processors", "Где хранятся и кто имеет доступ", "Де зберігаються та хто має доступ"),
     L("Los datos del servicio, en servidores de la Unión Europea. Los proveedores de alojamiento, correo y reconocimiento de documentos actúan como encargados. No vendemos datos.",
       "Service data is stored on servers in the European Union. Hosting, email and document recognition providers act as processors. We do not sell data.",
       "Данные сервиса хранятся на серверах в Евросоюзе. Провайдеры хостинга, почты и распознавания документов выступают обработчиками. Мы не продаём данные.",
       "Дані сервісу зберігаються на серверах у Євросоюзі. Провайдери хостингу, пошти та розпізнавання документів виступають обробниками. Ми не продаємо дані.")),
    (L("Tus derechos", "Your rights", "Ваши права", "Ваші права"),
     L("Acceso, rectificación, supresión, limitación, oposición y portabilidad: escribe a ritmoops@gmail.com. También puedes reclamar ante la Agencia Española de Protección de Datos.",
       "Access, rectification, erasure, restriction, objection and portability: write to ritmoops@gmail.com. You may also complain to the Spanish Data Protection Agency (AEPD).",
       "Доступ, исправление, удаление, ограничение, возражение и переносимость: пишите на ritmoops@gmail.com. Можно также подать жалобу в Испанское агентство по защите данных (AEPD).",
       "Доступ, виправлення, видалення, обмеження, заперечення та перенесення: пишіть на ritmoops@gmail.com. Можна також подати скаргу до Іспанського агентства із захисту даних (AEPD).")),
    ("Cookies", L("Este sitio no usa cookies de analítica ni de publicidad. La aplicación app.ritmo-ops.com usa una cookie técnica de sesión.", "This site uses no analytics or advertising cookies. The app at app.ritmo-ops.com uses a technical session cookie.",
                  "Сайт не использует аналитические и рекламные cookies. Приложение app.ritmo-ops.com использует техническую сессионную cookie.", "Сайт не використовує аналітичні та рекламні cookies. Застосунок app.ritmo-ops.com використовує технічну сесійну cookie.")),
])
LEGAL = ("legal", [
    (H_OWNER, L(HOLDER, HOLDER, HOLDER, HOLDER)),
    (L("Objeto", "Purpose", "Назначение", "Призначення"), L("El sitio informa sobre los servicios y productos de RITMO. No constituye una oferta vinculante.", "The site informs about RITMO services and products. It is not a binding offer.", "Сайт информирует об услугах и продуктах RITMO и не является публичной офертой.", "Сайт інформує про послуги та продукти RITMO і не є публічною офертою.")),
    (L("Propiedad intelectual", "Intellectual property", "Интеллектуальная собственность", "Інтелектуальна власність"), L("Los contenidos y el diseño pertenecen a su titular. Las marcas de terceros pertenecen a sus propietarios.", "Content and design belong to the owner. Third-party marks belong to their owners.", "Материалы и дизайн принадлежат владельцу сайта. Товарные знаки третьих лиц принадлежат их правообладателям.", "Матеріали та дизайн належать власнику сайту. Товарні знаки третіх осіб належать їхнім правовласникам.")),
    (L("Demostraciones", "Demonstrations", "Демонстрации", "Демонстрації"), L("Las interfaces, cifras y escenas son ilustrativas.", "Interfaces, figures and scenes are illustrative.", "Интерфейсы, цифры и сцены носят иллюстративный характер.", "Інтерфейси, цифри та сцени мають ілюстративний характер.")),
    (L("Ley aplicable", "Governing law", "Применимое право", "Застосовне право"), L("Legislación española.", "Spanish law.", "Законодательство Испании.", "Законодавство Іспанії.")),
])


def legal_page(m, data):
    t = m.t
    key, parts = data
    body = "".join("<h2>%s</h2><p>%s</p>" % (t(a), t(b)) for a, b in parts)
    return ('<section class="phead"><div class="wrap"><div class="prose"><h1>%s</h1>%s<p class="note">%s</p></div></div></section>') % (
        t(PAGES[key]["nav"]), body, t(REVIEW))


# ---------- прежние отраслевые страницы ----------
def industry(m, name):
    docs4 = [
        ("Entradas de proveedor", "La foto llega desde el grupo o se sube desde el navegador. Ritmo lee las líneas, aplica descuentos y cuadra el pie del albarán, aunque tenga varios tipos de IVA."),
        ("Actas de baja", "La cocina escribe la merma en el grupo de siempre. Los mensajes del día se juntan en una sola acta con su cuenta de baja."),
        ("Traspasos entre locales", "Se crea la salida en el local que entrega y la entrada en el que recibe, con la misma referencia, a coste o con el margen que decidáis."),
        ("Actas de producción", "El obrador escribe lo que ha producido: se descuentan los ingredientes por el escandallo y entra el producto terminado."),
    ]
    com = [
        ("Lectura de documentos", "Foto, PDF o varias páginas: proveedor, NIF, número, fecha, líneas con descuentos y pie con varios tipos de IVA."),
        ("Comprobación de sumas", "Si las líneas no cuadran con el documento, se ve al momento."),
        ("Control de precios", "Cada artículo se compara con la compra anterior del mismo proveedor."),
        ("Catálogo propio", "El nombre del proveedor se enlaza una vez con vuestro artículo y se recuerda."),
        ("Movimientos entre almacenes", "Los traslados quedan documentados en los dos almacenes."),
        ("Varios almacenes y usuarios", "Cada almacén con sus permisos; el responsable revisa y confirma."),
    ]
    if name == "restaurantes":
        title, h1, lead, items, giant = ("Para restaurantes — RITMO OPS", "El almacén del restaurante, sin teclear una línea",
                                         "Vuestro equipo fotografía el albarán y escribe en el grupo lo que se ha estropeado o trasladado. RITMO OPS lo convierte en documentos en vuestro sistema y os deja solo la revisión.", docs4, "RESTAURANTES")
    else:
        title, h1, lead, items, giant = ("Para comercio y almacenes — RITMO OPS", "Los albaranes de proveedor, leídos y comprobados",
                                         "RITMO OPS lee albaranes y facturas en foto o PDF, comprueba que las líneas cuadren, enlaza cada artículo con vuestro catálogo y avisa cuando sube un precio.", com, "COMERCIO")
    body = (m.phead(giant, h1, lead, "laptop", m.btn_lead("Solicitar una demo", topic="ops") + '<a class="btn btn-line" href="%s">RITMO OPS →</a>' % m.url("ops"))
            + m.cols(items)
            + m.section("SYRVE", "<h2>Nos integramos con vuestro sistema</h2><p class='lead'>La integración con Syrve está en producción. Otras conexiones se estudian según la API de cada programa. Los primeros albaranes de cada proveedor se revisan a mano para enlazar el catálogo.</p>",
                        shot(m, "shot-factura"))
            + m.cta("ops"))
    return title, lead, body
