# Модуль «Харчування в стаціонарі» (Варіант 11)

Доменний модуль медичної інформаційної системи для контролю дієтичного харчування пацієнтів стаціонару.

## Структура репозиторію

- `nutrition/models.py` — моделі `Diet`, `Dish`, `Patient` з перевіркою інваріантів.
- `nutrition/menu.py` — клас `DailyMenu` та спеціалізований виняток `IncompatibleDietError`.
- `main.py` — демонстрація 3 юз-кейсів та обробки порушення правила сумісності.
- `tests/test_nutrition.py` — 6 модульних тестів на `pytest` (юз-кейси, винятки, граничні умови).
- `Dockerfile` та `.dockerignore` — конфігурація контейнеризації застосунку без тестових файлів.
- `.github/workflows/ci.yml` — конвеєр GitHub Actions (стадії `test` та `build`).

## Запуск

```bash
python main.py
pytest -v
```

## СІ

Автоматизована перевірка та збірка виконуються через GitHub Actions (`.github/workflows/ci.yml`) на кожен `push` та `pull_request` у гілку `main`:

1. **`test`** — встановлює `pytest` у середовищі Python 3.11 та запускає модульні тести (`pytest -v`).
2. **`build`** — запускається лише після успішної стадії `test`, збирає Docker-образ з `Dockerfile` та виконує контрольний запуск контейнера (`docker run --rm`).

Локальна збірка та запуск контейнера:

```bash
docker build -t optimed-nutrition .
docker run --rm optimed-nutrition
```