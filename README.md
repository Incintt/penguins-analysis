# Длиннее ласт — тяжелее пингвин?

Учебное исследование Palmer Penguins. В 342 полных наблюдениях r = 0,871. Внутри трёх видов r от 0,468 до 0,703. Медианная масса Gentoo выше на 1 300 г.

## Открыть
Скачайте репозиторий через Code → Download ZIP, распакуйте и откройте [reports/report.html](reports/report.html) в браузере. Нажмите на вид над графиком для фильтрации. [reports/harness.html](reports/harness.html) показывает правила и инструменты агента. GitHub в режиме просмотра кода показывает исходник HTML.

## Пересобрать оба отчёта
Из корня репозитория в Python 3.10+ со стандартной библиотекой выполните

    python3 scripts/build.py

Команда проверяет SHA-256, создаёт data/processed/clean.csv и summary.csv, запускает проверку MCP и обновляет обе страницы. Ожидается PASS, 344 исходные строки и 342 полные. Отдельная проверка — python3 scripts/test_mcp.py. Конфигурация OpenCode использует python3. Ключи и доступ к модели для пересборки не нужны.

## Источник и метод
[Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/), данные Gorman и Palmer Station LTER, CC0. [CSV из seaborn-data](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv). Снимок от 19.12.2026 в data/raw/. При отсутствии CSV скрипт делает один запрос и сверяет хеш с сохранённым. Если источник изменился, восстановите исходный CSV из Git. Для новой выборки сначала обновите план, ревью, контрольные числа и интерпретацию.

[План](PLAN.md) · [Ревью](PLAN_REVIEW.md) · [Правила](AGENTS.md) · [Сводка](data/processed/summary.csv)

В scripts/ source.py отвечает за снимок, build.py за статистику, audit.py за независимый расчёт, layout.py за общий стиль, charts.py и harness.py за страницы. В .opencode/ находятся инструкции для ревьюера и навыка html-report с шаблоном template.html. Сборка проверена через python3 scripts/build.py, подключение MCP — в OpenCode 2.5.1 и через python3 scripts/test_mcp.py.
