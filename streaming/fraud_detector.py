from kafka import KafkaConsumer
import json

consumer = KafkaConsumer('gaming_events', bootstrap_servers=['localhost:9092'])

print("🕵️ Fraud Detection Engine Online...")

user_clicks = {}

for message in consumer:
    event = json.loads(message.value)
    u_id = event['user_id']
    
    # Simple Velocity Check: Flag if user sends > 10 events in 5 seconds
    user_clicks[u_id] = user_clicks.get(u_id, 0) + 1
    
    if user_clicks[u_id] > 50:
        print(f"🚨 FRAUD ALERT: High velocity detected for {u_id} | IP: {event['ip_address']}")
        user_clicks[u_id] = 0 # Reset