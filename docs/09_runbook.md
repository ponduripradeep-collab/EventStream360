# Runbook

## Start Kafka
    docker compose up -d

## Start Producer
    python sensor_producer.py

## Start Bronze Spark
    spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1 streaming_consumer.py
