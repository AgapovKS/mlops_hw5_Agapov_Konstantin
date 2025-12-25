# mlops_hw5_Agapov_Konstantin

Проект демонстрирует автоматизированный конвейер переобучения и деплоя ML-модели с использованием Apache Airflow, Terraform  и уведомлений в Telegram о выводе новой версии модели в продакшен.

## Структура проекта

```text
├── dags/                  # DAG-и Airflow
│   └── ml_retrain_pipeline.py
├── config/                # Конфигурационные файлы Airflow
├── logs/                  # Логи Airflow (локально)
├── plugins/               # Плагины Airflow (при необходимости)
├── terraform/             # IaC: инфраструктура для ML-артефактов
├── venv/                  # Локальное виртуальное окружение
├── .env                   # Переменные окружения
├── docker-compose.yaml    # Локальный запуск Airflow
├── requirements.txt       # Python-зависимости
├── README.md              # Описание проекта
└── .gitignore
```

## Цель проекта

- Автоматизировать переобучение ML-модели
- Выполнять проверку качества новой версии
- Обновлять модель в продакшене только при успешной валидации
- Отправлять уведомление команде после деплоя
- Использовать подход Infrastructure as Code

## Логика DAG

DAG ml_retrain_pipeline реализует следующий pipeline:

```text
start
  ↓
train_model
  ↓
evaluate_model
  ↓
decide_deploy (branch)
   ├── deploy_model → notify_success
   └── abort_deploy
  ↓
end
```

Ключевые принципы:

1. Уведомление отправляется только после успешного деплоя
2. Версия модели задаётся через переменную окружения


## Используемые технологии

- Apache Airflow
- Docker / docker-compose
- Terraform (минимальная конфигурация)
- Telegram Bot API (уведомления)
- Python 3.x

## Переменные окружения

Файл .env (пример):

MODEL_VERSION=v2.3.1

TG_BOT_TOKEN=your_telegram_bot_token
TG_CHAT_ID=your_chat_id

AIRFLOW__CORE__LOAD_EXAMPLES=False


Важно: Файл .env не коммитится в репозиторий

## Запуск проекта локально
1️. Поднять Airflow
```
docker compose up -d
```

После запуска Airflow UI доступен по адресу:
```
http://localhost:8080
```

Логин / пароль (по умолчанию):

airflow / airflow

2. Проверить DAG
```
docker exec -it airflow-webserver airflow dags list
```

3. Протестировать задачи вручную
```
docker exec -it airflow-webserver airflow tasks test \
  ml_retrain_pipeline deploy_model 2025-01-10

docker exec -it airflow-webserver airflow tasks test \
  ml_retrain_pipeline notify_success 2025-01-10
```

4. Запустить DAG

Через Airflow UI → Trigger DAG

## Уведомления

В проекте реализовано уведомление через Telegram:

Сообщение отправляется после успешного deploy_model исодержит версию модели, оданко не срабатывает при падении пайплайна



## Инфраструктура

Папка terraform/ содержит минимальную IaC-конфигурацию для:

- хранения ML-артефактов
- версионирования моделей

Пример запуска:

```
cd terraform
terraform init
terraform apply
```


При тестировании необходимо:

1. проверить зелёный статус notify_success и убедиться, что уведомление пришло в Telegram
2. просмотреть логи задач в Airflow UI

## Скрины работы:
1. Скрины работы Airflow
<img width="1914" height="669" alt="image" src="https://github.com/user-attachments/assets/8abdd740-c516-432d-8190-962199c108e4" />

2. Заданная версия модели
<img width="941" height="70" alt="image" src="https://github.com/user-attachments/assets/6f0fd31e-1c93-4214-bbf0-dacbaf927c9c" />

3. Уведомление в Telegram боте (@agapov_mlops_bot)
<img width="1486" height="967" alt="image" src="https://github.com/user-attachments/assets/48b90f87-c51f-49bb-8a42-0c35a6b50450" />
