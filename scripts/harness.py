from layout import page

FLOW = [
    ('Я', 'запрос, подтверждение публикации'),
    ('opencode', 'модель из настроек OpenCode'),
    ('AGENTS.md', 'правила проекта'),
    ('Субагенты · skills · MCP', 'plan-reviewer · html-report · penguin-audit'),
    ('scripts/', 'source.py · build.py · audit.py · layout.py · charts.py · harness.py'),
    ('data/', 'raw/penguins.csv → processed/clean.csv, summary.csv'),
    ('reports/', 'report.html · harness.html'),
]

ROWS = [
    (
        'AGENTS.md',
        'правила проекта',
        'AGENTS.md',
        'Задаёт источник, одну выборку для вопросов, запрет заполнять пропуски и причинных выводов, порядок plan-reviewer → APPROVED → данные.',
        'Правила, которые агент читает до любых действий в репозитории.',
        'Инструкции; технических прав не даёт.',
    ),
    (
        'PLAN.md',
        'план исследования',
        'PLAN.md',
        'Два вопроса, поля species / flipper_length_mm / body_mass_g, критерии полноты, версия 2 после первого ревью.',
        'Фиксирует вопросы, метод и ограничения до сбора данных.',
        'Инструкции; не запускается кодом.',
    ),
    (
        'PLAN_REVIEW.md',
        'протокол ревью',
        'PLAN_REVIEW.md',
        'Два раунда проверки плана и источника, замечания и итоговый вердикт APPROVED.',
        'Доказательство, что план прошёл gate до загрузки CSV.',
        'Инструкции и запись результата; не запускается кодом.',
    ),
    (
        'plan-reviewer',
        'субагент',
        '.opencode/agents/plan-reviewer.md',
        'Проверяет план, доступность CSV, поля, пропуски, дисперсию и риск смешения видов; до APPROVED запрещает сохранять набор.',
        'Gate перед сбором данных.',
        'edit: deny; bash: ask (frontmatter агента).',
    ),
    (
        'html-report',
        'skill',
        '.opencode/skills/html-report/ (SKILL.md, template.html)',
        'Задаёт структуру отчёта и шаблон: вывод, медианы от нуля, SVG рассеяния, таблица n и r, «Как считали», «Ограничения».',
        'Единый офлайн-вид report.html и harness.html при каждой пересборке.',
        'Своих прав нет; шаблон применяется скриптом layout.py.',
    ),
    (
        'penguin-audit',
        'MCP-сервер (stdio)',
        'opencode.json + scripts/audit.py',
        'Инструмент check_summary независимо пересчитывает n, медиану и r по исходному CSV и сверяет с summary.csv.',
        'Вторая независимая проверка цифр перед выпуском отчётов.',
        'Только чтение data/raw/penguins.csv, data/processed/clean.csv и summary.csv; один инструмент check_summary.',
    ),
    (
        'opencode.json',
        'конфигурация OpenCode',
        'opencode.json',
        'Подключает MCP penguin-audit командой python3 scripts/audit.py; запрашивает подтверждение для команд и правок.',
        'Переносимая настройка MCP и прав в проекте.',
        'bash: ask, edit: ask; у plan-reviewer отдельно edit: deny.',
    ),
    (
        'scripts/source.py',
        'скрипт',
        'scripts/source.py',
        'Проверяет наличие APPROVED, при отсутствии CSV скачивает его, сверяет SHA-256 и отдаёт путь к снимку.',
        'Защита от подмены источника и офлайн-воспроизводимость.',
        'Сеть только при отсутствии data/raw/penguins.csv; чтение и запись снимка.',
    ),
    (
        'scripts/build.py',
        'скрипт сборки',
        'scripts/build.py',
        'Считает медианы и r, пишет data/processed/, запускает test_mcp.py, charts.py и harness.py.',
        'Одна команда python3 scripts/build.py пересобирает данные и оба HTML.',
        'Запускается вручную; вызывает test_mcp.py и генераторы отчётов.',
    ),
    (
        'scripts/audit.py',
        'MCP-сервер',
        'scripts/audit.py',
        'Отвечает на JSON-RPC по stdio (initialize, tools/list, tools/call check_summary) и пересчитывает статистику.',
        'Независимый контроль без внешних библиотек.',
        'Только чтение фиксированных файлов проекта; записи нет.',
    ),
    (
        'scripts/test_mcp.py',
        'клиент проверки',
        'scripts/test_mcp.py',
        'Запускает сервер по команде из opencode.json, вызывает check_summary; ошибка останавливает сборку.',
        'Автоматический smoke-тест MCP в build.py.',
        'Запуск дочернего процесса; читает opencode.json и файлы данных.',
    ),
    (
        'scripts/layout.py',
        'скрипт',
        'scripts/layout.py',
        'Читает template.html навыка html-report, подставляет nav, заголовок, контент и футер, пишет страницы в reports/.',
        'Общий офлайн-шаблон без внешних ресурсов.',
        'Запись reports/report.html и reports/harness.html.',
    ),
    (
        'scripts/charts.py, scripts/harness.py',
        'генераторы отчётов',
        'scripts/charts.py, scripts/harness.py',
        'Строят содержимое report.html (вывод, CSS-шкалы, SVG, таблица) и harness.html (схема, таблица, ограничения) из посчитанных данных.',
        'Цифры и описание харнесса берутся из кода, а не правятся в HTML руками.',
        'Только запись reports/*.html через layout.py.',
    ),
]

NOT_CONNECTED = [
    'Внешние Python-библиотеки (pandas, numpy, matplotlib, requests) — не подключены: расчёты, SVG, HTTP и JSON-RPC работают на стандартной библиотеке, поэтому пересборка не требует установки пакетов.',
    'Браузерный MCP (Playwright) — в проекте не настроен: источник проверяется через urllib и SHA-256, а HTML-страницы проверяются офлайн без браузера.',
    'Другие MCP-серверы, веб-поиск и базы данных — не нужны для одного CSV; в opencode.json подключён только penguin-audit.',
    'Секреты, ключи и доступ к модели для пересборки — не требуются; файлы .env* в .gitignore.',
    'CI и внешний линтер — не подключены: роль проверки выполняют build.py и test_mcp.py при каждом запуске.',
]


def render():
    flow = ''
    for i, (title, sub) in enumerate(FLOW):
        if i:
            flow += '<span class="arrow">→</span>'
        flow += f'<span class="node">{title}<small>{sub}</small></span>'

    rows = ''
    for name, kind, path, what, why, rights in ROWS:
        rows += (
            f'<tr><td><strong>{name}</strong></td><td>{kind}</td><td><code>{path}</code></td>'
            f'<td>{what}</td><td>{why}</td><td>{rights}</td></tr>'
        )

    limits = ''.join(f'<li>{item}</li>' for item in NOT_CONNECTED)

    page('harness', 'Как агент проверяет исследование', f"""
    <p>Проект собран в Codex, роли и права описаны файлами в репозитории. Конфигурация OpenCode и локальный MCP проверены в OpenCode 2.5.1 (opencode mcp list) и отдельным stdio-клиентом scripts/test_mcp.py.</p>
    <aside>Правила → план → ревью → исправления → APPROVED<br>↓<br>Снимок CSV → расчёты → независимая проверка MCP → два HTML</aside>
    <section><h2>01 / Схема связки</h2>
    <div class="flow">{flow}</div>
    <p><small>Модель в репозитории не зафиксирована — используется модель из глобальных настроек OpenCode. Все стрелки идут сверху вниз по цепочке; данные и отчёты пересобирает scripts/build.py.</small></p></section>
    <section><h2>02 / Компоненты, роли и права</h2>
    <table class="stack compact"><thead><tr><th>Элемент</th><th>Тип</th><th>Где настроен</th><th>Что делает</th><th>Зачем в проекте</th><th>Какие права</th></tr></thead><tbody>{rows}</tbody></table></section>
    <section><h2>03 / Что намеренно не подключено</h2>
    <ul>{limits}</ul></section>
    <section><h2>04 / Как повторить</h2><p>Из корня выполните <code>python3 scripts/build.py</code>. Отдельный тест сервера — <code>python3 scripts/test_mcp.py</code>. Сеть нужна только при отсутствии исходного CSV. Для сборки достаточно Python 3.10+ без пакетов и ключей.</p>
    <h2>Что остановит сборку</h2><p>Неверная контрольная сумма, неизвестный вид, нулевая дисперсия, незаполненный плейсхолдер шаблона или расхождение со вторым расчётом. При изменении исходных данных нужно заново согласовать план и пересмотреть контрольные числа и выводы.</p></section>""")
