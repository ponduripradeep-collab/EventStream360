# 🏭 EventStream360 — Kafka Producer

This folder contains the **Python real-time producer** that simulates train sensor data and publishes it to the Kafka topic:

eventstream-sensor-events


The producer continuously generates JSON-formatted events every second and streams them into Kafka.  
This acts as the **starting point** of the EventStream360 real-time data pipeline.

---

## 📦 1. Install Dependencies

This project uses `kafka-python`.

Install it:

```bash
pip install kafka-python
```

## ️ 2. Run the Producer

From the project root:
```bash
cd producer
python sensor_producer.py
```
You should see output like:
```bash
Starting EventStream360 producer...
Sent: {'train_id': 'TR100', 'timestamp': '2025-11-22T18:19:31', 'speed': 43.03, 'engine_temp': 205.96}
Sent: {'train_id': 'TR101', 'timestamp': '2025-11-22T18:19:32', 'speed': 34.77, 'engine_temp': 189.55}
```
## 🧠 3. What This Producer Does

Every second, it generates a JSON event with:

train_id

timestamp

gps_lat (optional in future versions)

gps_lon (optional in future versions)

speed

engine_temp

Example event:
```json
{
  "train_id": "TR100",
  "timestamp": "2025-11-22T18:19:33.393Z",
  "speed": 12.85,
  "engine_temp": 245.2
}
```
## 📤 4. How Events Are Sent to Kafka

The producer sends the generated JSON to:
```python
producer.send("eventstream-sensor-events", event)
```
Kafka stores these events across 3 partitions, enabling:

. parallel consumption

. scalable ingestion

. real-time processing


## 🖥 5. View Your Events in Kafka UI

Open:

👉 http://localhost:8080

→ Select Cluster: eventstream
→ Open Topics
→ Click eventstream-sensor-events
→ Click Messages

You will see the incoming events in real time.

## 🛠 6. Troubleshooting
✔ Producer runs but UI shows no messages

Make sure:

Kafka cluster is running (docker compose up -d)

Topic exists (eventstream-sensor-events)

UI is reading from offset = 0 or “from beginning”

✔ JSON decode issues in consumers

Restart topic OR skip invalid messages.

## 🎉 7. Next Step
Proceed to:

../consumer/

to build the Kafka consumer and complete the producer → Kafka → consumer loop.