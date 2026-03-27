from kafka import KafkaConsumer
import json
from sqlalchemy import text
from backend.db import engine

consumer = KafkaConsumer(
    'ai-events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Waiting for messages...")

for msg in consumer:
    data = msg.value
    print("Received:", data)

    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO events (command, output, timestamp)
            VALUES (:command, :output, :timestamp)
        """), data)
        conn.commit()