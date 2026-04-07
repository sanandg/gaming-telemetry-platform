import json
import random
import time
from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers=['localhost:9092'], value_serializer=lambda v: json.dumps(v).encode('utf-8'))

def generate_gaming_event():
    user_id = f"user_{random.randint(1, 1000)}"
    # Fraud Signal: Simulate a "Bot" clicking 100 times a second
    is_bot = random.random() > 0.98
    
    return {
        "event_timestamp": int(time.time()),
        "user_id": user_id,
        "event_type": "transaction" if random.random() > 0.7 else "game_action",
        "amount_usd": round(random.uniform(0.99, 99.99), 2),
        "ip_address": "192.168.1.1" if is_bot else f"10.0.0.{random.randint(1, 255)}",
        "is_bot_behavior": is_bot
    }

while True:
    producer.send('gaming_events', generate_gaming_event())
    time.sleep(0.01 if random.random() > 0.98 else 0.5) # Variable velocity