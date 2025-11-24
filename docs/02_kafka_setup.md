# Kafka Setup

## Start Kafka
    docker compose up -d

## Verify Containers
    docker ps

## List Topics
    docker exec -it kafka kafka-topics --bootstrap-server localhost:9092 --list

## Kafka UI
    http://localhost:8080
