# Currency Parser Project

Проект для парсинга валютных курсов Европейского Центрального Банка (ECB) и их обработки в ETL‑пайплайне.

## 📂 Структура
- `src/` — исходный код парсера.
- `scripts/run.sh` — скрипт запуска ETL.
- `requirements.txt` — зависимости проекта.
- `.gitignore` — исключения для Git.

## 🚀 Установка и запуск
1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/username/currency_parser.git
   cd currency_parser

2. Установить зависимости:
    bash
    pip install -r requirements.txt

3. Запустить ETL:
    bash
    bash scripts/run.sh

## 🔄 Интеграция с Airflow
Для автоматизации запуска ETL используется Apache Airflow.

1. Скопируйте `dags/currency_etl_dag.py` в папку `~/airflow/dags`.
2. Запустите Airflow:
   ```bash
   airflow api-server --port 8080
   airflow scheduler


⚙️ Зависимости
requests — загрузка XML с сайта ЕЦБ.
psycopg2-binary — подключение к PostgreSQL.
pandas — обработка данных.

📌 Цель проекта
Автоматизировать загрузку валютных курсов.
Обработать данные в ETL‑пайплайне.
Сохранить результат в базу данных для анализа.