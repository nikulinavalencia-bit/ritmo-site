# -*- coding: utf-8 -*-
"""Тексты сайта. Каждая запись: (ES, EN, RU, UK)."""


def L(es, en, ru, uk):
    return (es, en, ru, uk)


UI = dict(
    tagline=L("Soluciones digitales<br>para tu negocio", "Digital solutions<br>for your business", "Цифровые решения<br>для вашего бизнеса", "Цифрові рішення<br>для вашого бізнесу"),
    solutions=L("Soluciones", "Solutions", "Решения", "Рішення"),
    products=L("Productos", "Products", "Продукты", "Продукти"),
    services=L("Servicios", "Services", "Услуги", "Послуги"),
    cases=L("Casos", "Cases", "Кейсы", "Кейси"),
    about=L("Nosotros", "About", "О нас", "Про нас"),
    contacts=L("Contacto", "Contact", "Контакты", "Контакти"),
    contact_us=L("Contáctanos", "Contact us", "Связаться с нами", "Зв’язатися з нами"),
    consult=L("Pedir consulta", "Get a consultation", "Получить консультацию", "Отримати консультацію"),
    watch=L("Ver vídeo", "Watch video", "Смотреть видео", "Дивитися відео"),
    soon_video=L("(próximamente)", "(coming soon)", "(скоро)", "(незабаром)"),
    video_wait=L("El vídeo de demostración está en preparación. Mientras tanto, podemos enseñarte el sistema en directo.",
                 "The demo video is being prepared. Meanwhile we can show you the system live.",
                 "Демонстрационное видео готовится. Пока что можем показать систему вживую.",
                 "Демонстраційне відео готується. Поки що можемо показати систему наживо."),
    all_solutions=L("Todas las soluciones", "All solutions", "Все решения", "Усі рішення"),
    soon=L("Próximamente", "Coming soon", "Скоро", "Незабаром"),
    from_=L("desde", "from", "от", "від"),
    month=L("mes", "month", "мес", "міс"),
    more=L("Saber más", "Learn more", "Подробнее", "Докладніше"),
    open_ops=L("Abrir RITMO OPS", "Open RITMO OPS", "Открыть RITMO OPS", "Відкрити RITMO OPS"),
    preorder=L("Preinscripción", "Pre-register", "Предварительная регистрация", "Попередня реєстрація"),
    demo_note=L("Interfaces y cifras de demostración: no son datos de clientes. Escena ilustrativa, no son fotos de nuestro equipo.",
                "Demo interfaces and figures, not client data. Illustrative scene, not photos of our staff.",
                "Интерфейсы и цифры демонстрационные, это не данные клиентов. Сцена иллюстративная, это не фото сотрудников.",
                "Інтерфейси та цифри демонстраційні, це не дані клієнтів. Сцена ілюстративна, це не фото співробітників."),
    skip=L("Saltar al contenido", "Skip to content", "Перейти к содержимому", "Перейти до вмісту"),
    menu=L("Menú", "Menu", "Меню", "Меню"),
    close=L("Cerrar", "Close", "Закрыть", "Закрити"),
    privacy=L("Política de privacidad", "Privacy policy", "Политика конфиденциальности", "Політика конфіденційності"),
    legal=L("Aviso legal", "Legal notice", "Юридическая информация", "Юридична інформація"),
    company=L("Empresa", "Company", "Компания", "Компанія"),
    app=L("Entrar en la aplicación", "Log in to the app", "Войти в приложение", "Увійти в застосунок"),
    discuss=L("Cuéntanos tu proceso. Te diremos qué se puede automatizar.",
              "Tell us about your process. We will say what can be automated.",
              "Расскажите о вашем процессе. Скажем, что в нём можно автоматизировать.",
              "Розкажіть про ваш процес. Скажемо, що в ньому можна автоматизувати."),
)

HERO = dict(
    h1=L("Automatizamos<br>y hacemos crecer<br>tu negocio", "We automate<br>and grow<br>your business", "Автоматизируем<br>и развиваем<br>ваш бизнес", "Автоматизуємо<br>та розвиваємо<br>ваш бізнес"),
    subs=L("CRM · ERP · Agentes IA · Analítica<br>Finanzas · Integraciones · Webs", "CRM · ERP · AI agents · Analytics<br>Finance · Integrations · Websites", "CRM · ERP · AI-агенты · Аналитика<br>Финансы · Интеграции · Сайты", "CRM · ERP · AI-агенти · Аналітика<br>Фінанси · Інтеграції · Сайти"),
    desc=L("Creamos productos digitales, plataformas y soluciones de gestión para restaurantes, retail y otros sectores. Nos quedamos con la operativa, ajustamos los procesos y liberamos tu recurso principal: el tiempo.",
           "We build digital products, platforms and management solutions for restaurants, retail and other industries. We take over the routine, set up processes and free your most valuable resource: time.",
           "Создаём цифровые продукты, платформы и управленческие решения для ресторанов, ритейла и других отраслей. Забираем операционку, настраиваем процессы и освобождаем ваш главный ресурс — время.",
           "Створюємо цифрові продукти, платформи та управлінські рішення для ресторанів, ритейлу та інших галузей. Забираємо операційку, налаштовуємо процеси та звільняємо ваш головний ресурс — час."),
)
SCREEN_LIST = L(["Proyectos", "Automatización", "Integraciones", "Analítica", "Soporte"],
                ["Projects", "Automation", "Integrations", "Analytics", "Support"],
                None,
                ["Проєкти", "Автоматизація", "Інтеграції", "Аналітика", "Підтримка"])

# icon, page, title, small
DIRS = [
    ("layers", "websites", L("Webs", "Websites", "Сайты", "Сайти"), L("y landings", "and landing pages", "и лендинги", "та лендинги")),
    ("grid", "crm", L("CRM y ERP", "CRM & ERP", "CRM и ERP", "CRM та ERP"), L("a tu medida", "built for you", "под ваш бизнес", "під ваш бізнес")),
    ("spark", "ai-agents", L("Agentes IA", "AI agents", "AI-агенты", "AI-агенти"), L("y automatización", "and automation", "и автоматизация", "та автоматизація")),
    ("bars", "analytics", L("Analítica", "Analytics", "Аналитика", "Аналітика"), L("y paneles", "and dashboards", "и дашборды", "та дашборди")),
    ("puzzle", "integrations", L("Integraciones", "Integrations", "Интеграции", "Інтеграції"), L("(Syrve, bancos, etc.)", "(Syrve, banks, etc.)", "(Syrve, банки и др.)", "(Syrve, банки тощо)")),
    ("coins", "finance", L("Módulos", "Finance", "Финансовые", "Фінансові"), L("financieros", "modules", "модули", "модулі")),
]

OPS_DESC = L("Carga y procesamiento de albaranes<br>para restaurantes", "Delivery-note intake and processing<br>for restaurants", "Загрузка и обработка накладных<br>для ресторанов", "Завантаження та обробка накладних<br>для ресторанів")
DOCS_DESC = L("Facturas electrónicas, preparación para VERI*FACTU, áreas para gestorías y autónomos",
              "E-invoices, VERI*FACTU readiness work, portals for gestorías and autónomos",
              "Электронные счета, подготовка к VERI*FACTU, кабинеты для gestorías и autónomos",
              "Електронні рахунки, підготовка до VERI*FACTU, кабінети для gestorías та autónomos")

# ---------- laptop demo interfaces ----------
TABS = L(["ERP", "CRM", "Finanzas", "Restaurante", "Portal", "Webs"], ["ERP", "CRM", "Finance", "Restaurant", "Portal", "Websites"],
         ["ERP", "CRM", "Финансы", "Ресторан", "Портал", "Сайты"], ["ERP", "CRM", "Фінанси", "Ресторан", "Портал", "Сайти"])


def app(name, nav, k1, v1, d1, k2, pct, v2, d2, chart, bars):
    return dict(name=name, nav=nav, k1=k1, v1=v1, d1=d1, k2=k2, pct=pct, v2=v2, d2=d2, chart=chart, bars=bars)


NAV_ERP = L(["Panel", "Ventas", "Compras", "Finanzas", "Analítica", "Personal", "Integraciones"], ["Dashboard", "Sales", "Purchasing", "Finance", "Analytics", "Staff", "Integrations"],
            ["Дашборд", "Продажи", "Закупки", "Финансы", "Аналитика", "Персонал", "Интеграции"], ["Дашборд", "Продажі", "Закупівлі", "Фінанси", "Аналітика", "Персонал", "Інтеграції"])
APPS = [
    app("ERP", NAV_ERP, L("Ingresos hoy", "Revenue today", "Выручка сегодня", "Виторг сьогодні"), "€12 480", "+8,4%",
        L("Food cost", "Food cost", "Фудкост", "Фудкост"), 28.6, "28,6%", "−2,1", L("Ventas por día", "Sales by day", "Продажи по дням", "Продажі по днях"), [22, 30, 36, 46, 54, 66, 80, 70, 100]),
    app("CRM", L(["Embudo", "Clientes", "Solicitudes", "Tareas", "Ofertas", "Informes"], ["Pipeline", "Clients", "Leads", "Tasks", "Quotes", "Reports"], ["Воронка", "Клиенты", "Заявки", "Задачи", "Предложения", "Отчёты"], ["Воронка", "Клієнти", "Заявки", "Задачі", "Пропозиції", "Звіти"]),
        L("Solicitudes nuevas", "New leads", "Новые заявки", "Нові заявки"), "48", "+12%", L("Conversión", "Conversion", "Конверсия", "Конверсія"), 34, "34%", "+3,2",
        L("Etapas del embudo", "Pipeline stages", "Этапы воронки", "Етапи воронки"), [100, 86, 68, 57, 44, 34, 27, 21, 16]),
    app("FINANCE", L(["Resumen", "Ingresos", "Gastos", "Caja", "Presupuesto", "Informes"], ["Overview", "Income", "Expenses", "Cash", "Budget", "Reports"], ["Сводка", "Доходы", "Расходы", "Касса", "Бюджет", "Отчёты"], ["Зведення", "Доходи", "Витрати", "Каса", "Бюджет", "Звіти"]),
        L("Saldo disponible", "Cash available", "Остаток денег", "Залишок коштів"), "€86 300", "+4,1%", L("Margen", "Margin", "Маржа", "Маржа"), 19, "19%", "+1,4",
        L("Flujo de caja", "Cash flow", "Движение денег", "Рух коштів"), [48, 62, 40, 71, 55, 84, 66, 90, 78]),
    app("RESTO", L(["Salas", "Cocina", "Almacén", "Compras", "Turnos", "Mermas"], ["Floor", "Kitchen", "Stock", "Purchasing", "Shifts", "Waste"], ["Залы", "Кухня", "Склад", "Закупки", "Смены", "Списания"], ["Зали", "Кухня", "Склад", "Закупівлі", "Зміни", "Списання"]),
        L("Cubiertos hoy", "Covers today", "Гости сегодня", "Гості сьогодні"), "214", "+6%", L("Labor cost", "Labor cost", "Labor cost", "Labor cost"), 31, "31%", "−0,8",
        L("Ocupación por hora", "Load by hour", "Загрузка по часам", "Завантаження по годинах"), [18, 42, 88, 74, 35, 28, 60, 96, 52]),
    app("PORTAL", L(["Inicio", "Documentos", "Solicitudes", "Vacaciones", "Equipo", "Noticias"], ["Home", "Documents", "Requests", "Leave", "Team", "News"], ["Главная", "Документы", "Заявки", "Отпуска", "Команда", "Новости"], ["Головна", "Документи", "Заявки", "Відпустки", "Команда", "Новини"]),
        L("Tareas abiertas", "Open tasks", "Открытые задачи", "Відкриті задачі"), "27", "−5", L("A tiempo", "On time", "В срок", "Вчасно"), 91, "91%", "+4",
        L("Solicitudes por semana", "Requests per week", "Заявки по неделям", "Заявки по тижнях"), [52, 47, 63, 58, 70, 49, 66, 74, 61]),
    app("WEB", L(["Páginas", "Catálogo", "Pedidos", "Formularios", "SEO", "Idiomas"], ["Pages", "Catalog", "Orders", "Forms", "SEO", "Languages"], ["Страницы", "Каталог", "Заказы", "Формы", "SEO", "Языки"], ["Сторінки", "Каталог", "Замовлення", "Форми", "SEO", "Мови"]),
        L("Visitas hoy", "Visits today", "Визиты сегодня", "Візити сьогодні"), "1 930", "+11%", L("Formularios", "Form rate", "Заявки с сайта", "Заявки з сайту"), 7, "6,8%", "+0,9",
        L("Visitas por día", "Visits by day", "Визиты по дням", "Візити по днях"), [34, 41, 38, 56, 63, 59, 72, 85, 93]),
]

# ---------- story sections ----------
WEB = dict(
    giant="WEB EXPERIENCE",
    h=L("Creamos webs imposibles de ignorar.", "We build websites you can’t miss.", "Создаём сайты, которые невозможно не заметить.", "Створюємо сайти, які неможливо не помітити."),
    p=L("Diseño propio, carga rápida y conexión con tus sistemas: la web no es un folleto, es la entrada a tus procesos.",
        "Original design, fast loading and a link to your systems: a website is not a brochure but the entrance to your processes.",
        "Собственный дизайн, быстрая загрузка и связь с вашими системами: сайт — не буклет, а вход в ваши процессы.",
        "Власний дизайн, швидке завантаження та зв’язок з вашими системами: сайт — не буклет, а вхід у ваші процеси."),
    items=L(["Webs corporativas", "Tiendas online", "Webs de restaurantes", "Webs de servicios", "Plataformas educativas", "Áreas de cliente", "Aplicaciones web"],
            ["Corporate sites", "Online stores", "Restaurant sites", "Service sites", "Learning platforms", "Client portals", "Web apps"],
            ["Корпоративные сайты", "Интернет-магазины", "Ресторанные сайты", "Сайты услуг", "Образовательные платформы", "Личные кабинеты", "Интерактивные веб-приложения"],
            ["Корпоративні сайти", "Інтернет-магазини", "Ресторанні сайти", "Сайти послуг", "Освітні платформи", "Особисті кабінети", "Інтерактивні вебзастосунки"]),
    brands=["NORTE & CO", "ATELIER 9", "BRASA", "CLARO", "AULA", "PORTAL", "FLOW"],
    note=L("Proyectos conceptuales: marcas ficticias para mostrar estilos.", "Concept designs: fictional brands to show styles.", "Концептуальные макеты: вымышленные бренды для демонстрации стилей.", "Концептуальні макети: вигадані бренди для демонстрації стилів."),
)

CONTROL = dict(
    giant="BUSINESS CONTROL",
    h=L("Tu negocio no tiene que adaptarse a un programa ajeno. Creamos el programa para tu negocio.",
        "Your business shouldn’t adapt to someone else’s software. We build software for your business.",
        "Ваш бизнес не должен подстраиваться под чужую программу. Мы создаём программу под ваш бизнес.",
        "Ваш бізнес не повинен підлаштовуватися під чужу програму. Ми створюємо програму під ваш бізнес."),
    p=L("El desarrollo a medida sigue tus procesos y puede reducir lo que pagas en licencias de terceros. Si el proyecto necesita servicios externos (alojamiento, IA, bancos), sus costes se indican de antemano.",
        "Custom development follows your processes and can cut what you pay for third-party licences. If a project needs external services (hosting, AI, banking), their cost is stated up front.",
        "Индивидуальная разработка повторяет ваши процессы и позволяет сократить расходы на сторонние лицензии. Если проекту нужны внешние сервисы (хостинг, AI, банки), их стоимость называем заранее.",
        "Індивідуальна розробка повторює ваші процеси та дає змогу скоротити витрати на сторонні ліцензії. Якщо проєкту потрібні зовнішні сервіси (хостинг, AI, банки), їхню вартість називаємо заздалегідь."),
    items=L(["Control financiero", "Gestión de personal", "Ventas", "Compras", "Tareas", "Documentos", "Operativa diaria", "Informes de gestión", "Conexión entre departamentos"],
            ["Financial control", "Staff management", "Sales", "Purchasing", "Task management", "Documents", "Daily operations", "Management reporting", "Connected departments"],
            ["Финансовый контроль", "Управление персоналом", "Продажи", "Закупки", "Управление задачами", "Документооборот", "Операционное управление", "Управленческая отчётность", "Интеграция подразделений"],
            ["Фінансовий контроль", "Управління персоналом", "Продажі", "Закупівлі", "Управління задачами", "Документообіг", "Операційне управління", "Управлінська звітність", "Інтеграція підрозділів"]),
)

AI = dict(
    giant="AI OFFICE",
    h=L("Una oficina digital de agentes IA", "A digital office of AI agents", "Цифровой офис AI-агентов", "Цифровий офіс AI-агентів"),
    p=L("Cada agente tiene su zona de trabajo. Las decisiones y las acciones hacia fuera las confirma una persona.",
        "Each agent has its own area of work. Decisions and external actions are confirmed by a person.",
        "У каждого агента своя зона работы. Решения и действия во внешнем мире подтверждает человек.",
        "У кожного агента своя зона роботи. Рішення та дії назовні підтверджує людина."),
    status=L("concepto", "concept", "концепт", "концепт"),
    note=L("Demostración conceptual. El alcance real de cada agente se define, desarrolla y comprueba en cada proyecto.",
           "Concept demonstration. The actual scope of each agent is defined, built and verified per project.",
           "Концептуальная демонстрация. Реальный набор функций каждого агента определяется, разрабатывается и проверяется в рамках проекта.",
           "Концептуальна демонстрація. Реальний набір функцій кожного агента визначається, розробляється та перевіряється в межах проєкту."),
)
# name, tasks, user message, reply
AGENTS = [
    ("AI Accountant", L(["Clasifica facturas y albaranes", "Avisa de documentos que faltan", "Prepara datos para la gestoría"], ["Sorts invoices and delivery notes", "Flags missing documents", "Prepares data for the accountant"], ["Разбирает счета и накладные", "Напоминает о недостающих документах", "Готовит данные для бухгалтера"], ["Розбирає рахунки та накладні", "Нагадує про відсутні документи", "Готує дані для бухгалтера"]),
     L("¿Qué facturas faltan este mes?", "Which invoices are missing this month?", "Каких счетов не хватает за этот месяц?", "Яких рахунків бракує за цей місяць?"),
     L("Faltan 3 de dos proveedores. Preparo el recordatorio para que lo apruebes.", "Three are missing from two suppliers. I’ve drafted a reminder for your approval.", "Не хватает трёх от двух поставщиков. Подготовил напоминание — подтвердите отправку.", "Бракує трьох від двох постачальників. Підготував нагадування — підтвердіть надсилання.")),
    ("AI Analyst", L(["Compara plan y real", "Señala desviaciones", "Resume los indicadores"], ["Compares plan and actual", "Points out deviations", "Summarises the metrics"], ["Сравнивает план и факт", "Показывает отклонения", "Делает сводку показателей"], ["Порівнює план і факт", "Показує відхилення", "Робить зведення показників"]),
     L("¿Por qué subió el food cost?", "Why did food cost go up?", "Почему вырос фудкост?", "Чому виріс фудкост?"),
     L("Subieron dos productos clave y aumentó la merma en cocina. Te muestro el detalle.", "Two key products went up and kitchen waste grew. Here is the breakdown.", "Подорожали две ключевые позиции и выросли списания на кухне. Показываю детали.", "Подорожчали дві ключові позиції та зросли списання на кухні. Показую деталі.")),
    ("AI Manager", L(["Reparte tareas", "Controla plazos", "Prepara el resumen del día"], ["Assigns tasks", "Tracks deadlines", "Prepares the daily summary"], ["Распределяет задачи", "Следит за сроками", "Готовит сводку дня"], ["Розподіляє задачі", "Стежить за термінами", "Готує зведення дня"]),
     L("¿Qué está atrasado?", "What is overdue?", "Что у нас просрочено?", "Що в нас прострочено?"),
     L("Dos tareas: inventario y pedido semanal. ¿Reasigno el pedido?", "Two tasks: stocktake and the weekly order. Shall I reassign the order?", "Две задачи: инвентаризация и недельный заказ. Переназначить заказ?", "Дві задачі: інвентаризація та тижневе замовлення. Перепризначити замовлення?")),
    ("AI Assistant", L(["Responde preguntas internas", "Prepara borradores", "Recuerda reuniones"], ["Answers internal questions", "Drafts texts", "Reminds about meetings"], ["Отвечает на внутренние вопросы", "Готовит черновики", "Напоминает о встречах"], ["Відповідає на внутрішні питання", "Готує чернетки", "Нагадує про зустрічі"]),
     L("Prepara una carta al proveedor.", "Draft a letter to the supplier.", "Подготовь письмо поставщику.", "Підготуй лист постачальнику."),
     L("Borrador listo. No se envía hasta que lo confirmes.", "Draft ready. Nothing is sent until you confirm.", "Черновик готов. Без вашего подтверждения не отправляю.", "Чернетка готова. Без вашого підтвердження не надсилаю.")),
    ("AI HR", L(["Recoge solicitudes del equipo", "Lleva el calendario de vacaciones", "Prepara encuestas"], ["Collects staff requests", "Keeps the leave calendar", "Prepares surveys"], ["Собирает заявки сотрудников", "Ведёт график отпусков", "Готовит опросы"], ["Збирає заявки співробітників", "Веде графік відпусток", "Готує опитування"]),
     L("Quiero vacaciones en mayo.", "I’d like leave in May.", "Хочу отпуск в мае.", "Хочу відпустку в травні."),
     L("Anotado. Envío la solicitud a tu responsable.", "Noted. I’m sending the request to your manager.", "Записал. Отправляю заявку руководителю.", "Записав. Надсилаю заявку керівнику.")),
    ("AI Sales", L(["Atiende solicitudes nuevas", "Prepara ofertas", "Programa seguimientos"], ["Handles new leads", "Prepares quotes", "Schedules follow-ups"], ["Принимает новые заявки", "Готовит предложения", "Планирует повторный контакт"], ["Приймає нові заявки", "Готує пропозиції", "Планує повторний контакт"]),
     L("¿Podéis hacer un evento para 40?", "Can you host an event for 40?", "Сможете принять мероприятие на 40 человек?", "Зможете прийняти захід на 40 людей?"),
     L("Sí, consulto fechas libres. ¿Qué día te interesa?", "Yes, let me check dates. Which day suits you?", "Да, проверяю свободные даты. Какой день вас интересует?", "Так, перевіряю вільні дати. Який день вас цікавить?")),
    ("AI Support", L(["Responde a clientes", "Deriva casos complejos", "Guarda el historial"], ["Replies to customers", "Escalates complex cases", "Keeps the history"], ["Отвечает клиентам", "Передаёт сложные случаи человеку", "Хранит историю обращений"], ["Відповідає клієнтам", "Передає складні випадки людині", "Зберігає історію звернень"]),
     L("No puedo entrar en mi cuenta.", "I can’t log in.", "Не могу войти в кабинет.", "Не можу увійти в кабінет."),
     L("Le envío los pasos. Si no funciona, lo paso a un compañero.", "Here are the steps. If it fails, I’ll hand over to a colleague.", "Отправляю шаги. Если не поможет — передам специалисту.", "Надсилаю кроки. Якщо не допоможе — передам фахівцю.")),
]

DATA = dict(
    giant="DATA INTO DECISIONS",
    h=L("Datos que se convierten en decisiones", "Data that turns into decisions", "Данные, которые становятся решениями", "Дані, що стають рішеннями"),
    p=L("Una sola imagen del negocio: por local, por departamento y consolidada.", "One picture of the business: by location, by department and consolidated.", "Единая картина бизнеса: по точкам, подразделениям и в целом.", "Єдина картина бізнесу: по точках, підрозділах і загалом."),
    items=L(["Ventas", "Ingresos y gastos", "Rentabilidad", "Flujo de caja", "Plan-real", "KPI", "Food cost", "Labor cost", "Por departamentos", "Consolidado"],
            ["Sales", "Income and expenses", "Profitability", "Cash flow", "Plan vs actual", "KPIs", "Food cost", "Labor cost", "By department", "Consolidated"],
            ["Продажи", "Доходы и расходы", "Прибыльность", "Движение денежных средств", "План-факт", "KPI", "Food Cost", "Labor Cost", "Аналитика по подразделениям", "Консолидированная аналитика"],
            ["Продажі", "Доходи та витрати", "Прибутковість", "Рух грошових коштів", "План-факт", "KPI", "Food Cost", "Labor Cost", "Аналітика по підрозділах", "Консолідована аналітика"]),
    plan=L("Plan", "Plan", "План", "План"), fact=L("Real", "Actual", "Факт", "Факт"),
)
# tab name, 3 kpis (label, value), fact, plan
CHARTS = [
    (L("Ventas", "Sales", "Продажи", "Продажі"), [(L("Mes", "Month", "Месяц", "Місяць"), "€214k"), (L("Plan-real", "Vs plan", "К плану", "До плану"), "104%"), (L("Ticket medio", "Avg. check", "Средний чек", "Середній чек"), "€27,4")], [62, 68, 71, 66, 79, 88, 84, 96], [60, 65, 70, 72, 76, 80, 85, 90]),
    (L("Rentabilidad", "Profit", "Прибыль", "Прибуток"), [(L("Beneficio", "Profit", "Прибыль", "Прибуток"), "€38k"), (L("Margen", "Margin", "Маржа", "Маржа"), "17,8%"), (L("Gastos", "Expenses", "Расходы", "Витрати"), "€176k")], [34, 41, 38, 52, 49, 63, 70, 74], [40, 42, 46, 50, 54, 58, 62, 66]),
    (L("Caja", "Cash flow", "Деньги", "Кошти"), [(L("Saldo", "Balance", "Остаток", "Залишок"), "€86k"), (L("Entradas", "Inflow", "Приход", "Надходження"), "€231k"), (L("Salidas", "Outflow", "Расход", "Видатки"), "€204k")], [55, 47, 66, 59, 73, 61, 80, 77], [50, 55, 60, 62, 65, 68, 70, 72]),
    (L("Costes", "Costs", "Затраты", "Собівартість"), [("Food cost", "28,6%"), ("Labor cost", "31,2%"), ("Prime cost", "59,8%")], [78, 74, 76, 70, 68, 66, 63, 60], [70, 70, 68, 68, 66, 66, 64, 64]),
]
MONTHS = L(["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago"], ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"], ["Янв", "Фев", "Мар", "Апр", "Май", "Июн", "Июл", "Авг"], ["Січ", "Лют", "Бер", "Кві", "Тра", "Чер", "Лип", "Сер"])

CONNECT = dict(
    giant="CONNECTED BUSINESS",
    h=L("Un centro de control para todos tus sistemas", "One control centre for all your systems", "Единый центр управления вашими системами", "Єдиний центр управління вашими системами"),
    p=L("Los datos entran una vez y llegan a donde hacen falta.", "Data is entered once and goes wherever it is needed.", "Данные вводятся один раз и попадают туда, где они нужны.", "Дані вводяться один раз і потрапляють туди, де вони потрібні."),
    nodes=L(["TPV / POS", "Syrve", "Bancos", "CRM", "ERP", "Telegram", "WhatsApp", "API", "Documentos", "Servicios externos"], ["POS", "Syrve", "Banks", "CRM", "ERP", "Telegram", "WhatsApp", "API", "E-documents", "External services"],
            ["POS", "Syrve", "Банки", "CRM", "ERP", "Telegram", "WhatsApp", "API", "Документооборот", "Внешние сервисы"], ["POS", "Syrve", "Банки", "CRM", "ERP", "Telegram", "WhatsApp", "API", "Документообіг", "Зовнішні сервіси"]),
    note=L("La integración con Syrve funciona en RITMO OPS. El resto se estudia según las posibilidades técnicas de cada sistema. Los nombres pertenecen a sus titulares y no implican asociación oficial.",
           "The Syrve integration is live in RITMO OPS. Others depend on what each system technically allows. Names belong to their owners and imply no official partnership.",
           "Интеграция с Syrve работает в RITMO OPS. Остальные подключения зависят от технических возможностей каждой системы. Названия принадлежат правообладателям и не означают официального партнёрства.",
           "Інтеграція з Syrve працює в RITMO OPS. Інші підключення залежать від технічних можливостей кожної системи. Назви належать правовласникам і не означають офіційного партнерства."),
)

TIME = dict(
    h=L("Te devolvemos tu tiempo.", "We give you your time back.", "Мы возвращаем вам время.", "Ми повертаємо вам час."),
    p=L("Nos quedamos con la operativa. Automatizamos la rutina. Unimos los sistemas. Ajustamos los procesos para que te dediques a hacer crecer el negocio.",
        "We take over operations. We automate routine. We connect systems. We set up processes so you can focus on growing the business.",
        "Забираем операционку. Автоматизируем рутину. Объединяем системы. Настраиваем процессы, чтобы вы могли заниматься развитием бизнеса.",
        "Забираємо операційку. Автоматизуємо рутину. Об’єднуємо системи. Налаштовуємо процеси, щоб ви могли займатися розвитком бізнесу."),
    four=[
        (L("Ahorro de tiempo", "Time saved", "Экономия времени", "Економія часу"), L("Menos tecleo, menos copiar entre programas.", "Less typing, less copying between programs.", "Меньше ручного ввода и переноса данных между программами.", "Менше ручного введення та перенесення даних між програмами.")),
        (L("Menos costes operativos", "Lower operating costs", "Снижение операционных расходов", "Зниження операційних витрат"), L("Menos errores y trabajo repetido.", "Fewer errors and less rework.", "Меньше ошибок и повторной работы.", "Менше помилок і повторної роботи.")),
        (L("Negocio transparente", "A transparent business", "Прозрачность бизнеса", "Прозорість бізнесу"), L("Cifras actuales en un solo sitio.", "Current figures in one place.", "Актуальные цифры в одном месте.", "Актуальні цифри в одному місці.")),
        (L("Control y escala", "Control and scale", "Контроль и масштабирование", "Контроль і масштабування"), L("Nuevos locales sin multiplicar la rutina.", "New locations without multiplying routine.", "Новые точки без кратного роста рутины.", "Нові точки без кратного зростання рутини.")),
    ],
)

FORM = dict(
    title=L("Cuéntanos tu tarea", "Tell us about your task", "Расскажите о вашей задаче", "Розкажіть про вашу задачу"),
    name=L("Nombre", "Name", "Имя", "Ім’я"), company=L("Empresa", "Company", "Компания", "Компанія"),
    sector=L("Sector", "Industry", "Сфера бизнеса", "Сфера бізнесу"), email=L("Email", "Email", "Email", "Email"),
    phone=L("Teléfono", "Phone", "Телефон", "Телефон"), topic=L("Área de interés", "Area of interest", "Интересующее направление", "Напрям, що цікавить"),
    task=L("Describe la tarea", "Describe the task", "Описание задачи", "Опис задачі"), channel=L("Cómo prefieres el contacto", "Preferred contact method", "Предпочтительный способ связи", "Бажаний спосіб зв’язку"),
    consent=L("Acepto el tratamiento de mis datos para responder a la solicitud según la", "I agree to my data being processed to answer this request under the",
              "Согласен(на) на обработку персональных данных для ответа на заявку согласно документу", "Погоджуюся на обробку персональних даних для відповіді на заявку згідно з документом"),
    send=L("Enviar solicitud", "Send request", "Отправить заявку", "Надіслати заявку"),
    other=L("Otro", "Other", "Другое", "Інше"),
    sectors=L(["Restauración", "Retail", "Servicios", "Producción", "Gestoría / autónomo", "Otro"], ["Restaurants", "Retail", "Services", "Manufacturing", "Accounting / self-employed", "Other"],
              ["Ресторанный бизнес", "Ритейл", "Услуги", "Производство", "Gestoría / autónomo", "Другое"], ["Ресторанний бізнес", "Ритейл", "Послуги", "Виробництво", "Gestoría / autónomo", "Інше"]),
    T=dict(
        invalid=L("Revisa los campos marcados.", "Please check the highlighted fields.", "Проверьте отмеченные поля.", "Перевірте позначені поля."),
        spam=L("Envío demasiado rápido. Inténtalo de nuevo en unos segundos.", "Sent too quickly. Try again in a few seconds.", "Слишком быстрая отправка. Повторите через несколько секунд.", "Надто швидке надсилання. Повторіть за кілька секунд."),
        sending=L("Enviando…", "Sending…", "Отправляем…", "Надсилаємо…"),
        sent=L("Solicitud enviada. Te responderemos pronto.", "Request sent. We’ll reply soon.", "Заявка отправлена. Мы скоро ответим.", "Заявку надіслано. Ми скоро відповімо."),
        fail=L("No se pudo enviar. Escríbenos a", "Could not send. Write to us at", "Не удалось отправить. Напишите нам:", "Не вдалося надіслати. Напишіть нам:"),
        mail=L("Abrimos tu correo con el texto preparado (también copiado). Pulsa «Enviar» allí. Si no se abre, escribe a", "We opened your mail app with the text ready (also copied). Press “Send” there. If it didn’t open, write to",
               "Открываем вашу почту с готовым текстом (он также скопирован). Нажмите там «Отправить». Если почта не открылась, напишите на", "Відкриваємо вашу пошту з готовим текстом (його також скопійовано). Натисніть там «Надіслати». Якщо пошта не відкрилась, напишіть на"),
    ),
)
