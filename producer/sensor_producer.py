import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def generate_event():
    return {
        "train_id": random.choice(["TR100", "TR101", "TR102"]),
        "timestamp": datetime.utcnow().isoformat(),
        "speed": round(random.uniform(0, 80), 2),
        "engine_temp": round(random.uniform(150, 260), 2),
    }

print("Starting EventStream360 producer...")

while True:
    event = generate_event()
    producer.send("eventstream-sensor-events", event)
    print("Sent:", event)
    time.sleep(1)
