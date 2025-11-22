from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'eventstream-sensor-events',
    bootstrap_servers='localhost:9092',
    group_id='eventstream360-consumer',
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)



print("Listening for messages...")
count =0

for msg in consumer:
    count+=1
    print("Received:", msg.value, count)
