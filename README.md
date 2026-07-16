# Pizzeria

Автоматизация тестирования сайта пиццерии на Python с Selenium, pytest и Allure.

## Структура проекта
```
Pizzeria/
├── tests/
│ ├── test_main_flow.py # Основной флоу (12 тестов)
│ ├── test_promo_flow.py # Флоу с промокодом (4 теста)
│ ├── test_bonus_flow.py # Флоу с бонусной системой (4 теста)
│ └── conftest.py # Фикстуры
├── src/
│ ├── pages/ # Page Object Model
│ └── utils/ # Логгер, хелперы
├── logs/
├── logging.ini
├── .flake8
├── .env
├── pytest.ini
└── environment.yml
```

## Установка

```bash
conda env create -f environment.yml
conda activate pizzeria

# Все тесты
pytest tests/

# Основной флоу
pytest tests/test_main_flow.py

# С Allure-отчётом
pytest tests/ --alluredir=allure-results
allure generate allure-results -o allure-report --clean
allure open allure-report

flake8 src/ tests/

