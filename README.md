# Лабораторная работа №9 — GitHub Actions

Автоматический запуск тестов калькулятора из ЛР №6 при push и pull request.

## Состав
- calculator.py — калькулятор.
- test_calculator.py — 25 тестовых случаев pytest.
- requirements.txt — зависимости.
- .github/workflows/run-tests.yml — установка Python и запуск тестов в Ubuntu.

## Локальная проверка
```powershell
python -m pip install -r requirements.txt
python -m pytest test_calculator.py -v --tb=short
```

## GitHub
Создайте публичный репозиторий lab9-ci-tests. Загрузите содержимое этой папки в корень репозитория, включая .github/workflows/run-tests.yml.
Не загружайте виртуальное окружение .venv и файлы других лабораторных.
После коммита откройте Actions → Python tests → test → Run pytest.
Успех: зелёная галочка и 25 passed.

Для демонстрации повторного запуска измените текст README.md и сохраните коммит.
Новый запуск должен появиться во вкладке Actions автоматически.
Проверка автоматического запуска
