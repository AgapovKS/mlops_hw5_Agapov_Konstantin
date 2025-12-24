import os
import requests
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.models import Variable  

# 1. Берем версию из окружения (Шаг 4 задания)
MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")

def train_model():
    print(f"Начинаем обучение модели версии {MODEL_VERSION}")

def evaluate_model():
    print(f"Валидация версии {MODEL_VERSION} пройдена успешно")

def deploy_model():
    print(f"Модель {MODEL_VERSION} выведена в прод")

def send_notification():
    """Отправка уведомления с использованием Airflow Variables"""
    try:
        token = Variable.get("telegram_token")
        chat_id = Variable.get("telegram_chat_id")
        
        message = f"Модель *{MODEL_VERSION}* развернута"
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        
        response = requests.post(url, json={
            "chat_id": chat_id, 
            "text": message, 
            "parse_mode": "Markdown"
        })
        response.raise_for_status() 
        print("Уведомление  отправлено в Telegram")
    except Exception as e:
        print(f"Ошибка при отправке уведомления: {e}")
        raise

with DAG(
    dag_id="ml_retrain_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=['mipt_homework']
) as dag:

    # Определение задач
    train = PythonOperator(
        task_id="train_model", 
        python_callable=train_model
    )
    
    evaluate = PythonOperator(
        task_id="evaluate_model", 
        python_callable=evaluate_model
    )
    
    deploy = PythonOperator(
        task_id="deploy_model", 
        python_callable=deploy_model
    )
    
    notify = PythonOperator(
        task_id="notify_success",
        python_callable=send_notification
    )

    # Установка зависимостей 
    train >> evaluate >> deploy >> notify