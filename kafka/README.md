# 🧱 Kafka Setup (Kafka + Zookeeper + Kafka UI)

This folder contains the Docker Compose file that launches:

- Kafka Broker
- Zookeeper
- Kafka UI (ProvectusLabs)

Start Kafka:

Start Kafka:
```bash
docker compose up -d
```

Stop Kafka:
```bash
docker compose down 
```


Check running containers:
```bash
 docker ps 
 ```
 | Component    | Purpose                                                   |
| ------------ | --------------------------------------------------------- |
| Zookeeper    | Coordination & metadata                                   |
| Kafka Broker | Stores messages in topics                                 |
| Kafka UI     | Visual interface to inspect cluster, topics, and messages |

📌 Create Topic
```bash 
docker exec -it kafka kafka-topics \
  --create \
  --topic eventstream-sensor-events \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 3
```

🔍 Browse Topics

Open:

👉 http://localhost:8080

You will see:

topics

partitions

consumer groups

messages

---

## 📝 Example docker-compose.yml

Below is the exact configuration used in this project:

```yaml
services:
  zookeeper:
    image: confluentinc/cp-zookeeper:7.5.0
    container_name: zookeeper
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
      ZOOKEEPER_TICK_TIME: 2000
    ports:
      - "2181:2181"

  kafka:
    image: confluentinc/cp-kafka:7.5.0
    container_name: kafka
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181

      # Two listeners: one for internal Docker, one for your host
      KAFKA_LISTENERS: INTERNAL://0.0.0.0:29092,EXTERNAL://0.0.0.0:9092
      KAFKA_ADVERTISED_LISTENERS: INTERNAL://kafka:29092,EXTERNAL://localhost:9092
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: INTERNAL:PLAINTEXT,EXTERNAL:PLAINTEXT
      KAFKA_INTER_BROKER_LISTENER_NAME: INTERNAL

      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS: 0

  kafka-ui:
    image: provectuslabs/kafka-ui:latest
    container_name: kafka-ui
    ports:
      - "8080:8080"
    environment:
      KAFKA_CLUSTERS_0_NAME: "eventstream"
      KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS: "kafka:29092"
    depends_on:
      - kafka
```▶ Starting the Kafka Cluster

Start all services:

docker compose up -d


Stop them:

docker compose down


Check containers:

docker ps

🧪 Create the Default Topic

This project uses:

```matlab 
eventstream-sensor-events

```

Create it:

docker exec -it kafka kafka-topics \
  --create \
  --topic eventstream-sensor-events \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 3


Verify:

docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092


You should see:

eventstream-sensor-events

🎉 You now have a fully working Kafka cluster.


