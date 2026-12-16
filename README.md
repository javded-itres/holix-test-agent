# holix-test-agent

Тестовый агент на фреймворке Holix. Это отдельный пакет: он не входит в колесо Holix и подключается точкой входа `holix.agent.extensions`.

Агент добавляет инструмент `framework_ping`. Тот возвращает `pong` и переданный текст. В списке команд появляется `/ping`.

Пакет `core` принадлежит репозиторию Holix и в этом каталоге его нет. Перед импортом `run.py` добавляет в `sys.path` соседний каталог `../Holix` или путь из `HOLIX_ROOT`. Класс инструмента импортируется полностью: `from core.tools.base import BaseTool`. Сборка агента — `from core.framework import build_agent` (`core/framework.py` в том же каталоге Holix).

## Установка

Из каталога этого репозитория, в то же окружение, где стоит Holix:

```bash
uv pip install -e ../Holix
uv pip install -e ".[dev]"
```

Проверка без модели:

```bash
pytest
holix extensions agent-list
```

В списке должен быть `test-agent`.

Автономный запуск одним файлом, из каталога репозитория. Интерпретатор — тот, где установлен Holix:

```bash
python run.py
python run.py вызови framework_ping с текстом привет
python run.py --profile default что такое 2+2
```

Без аргументов агент вызывает `framework_ping` с текстом «привет». Ответ инструмента: `pong: привет`. Файл сам собирает агента профиля и регистрирует инструмент, команда `holix` для этого не нужна.

Тот же ход через CLI, если пакет установлен:

```bash
holix -p default run "вызови framework_ping с текстом привет"
```

## Состав

| Файл | Назначение |
|------|------------|
| `holix_test_agent/tool.py` | Инструмент `framework_ping` |
| `holix_test_agent/extension.py` | Регистрация инструмента, `/ping` и строки в системный промпт |
| `run.py` | Автономный запуск: один ход агента |
| `tests/test_ping.py` | Вызов инструмента и разбор аргументов без модели |

Инструкция по фреймворку: в документации Holix страница «Фреймворк агентов» (`/docs/framework`).
