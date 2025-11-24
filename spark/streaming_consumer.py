from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json
from pyspark.sql.types import StructType, StructField, StringType, DoubleType

# 1. Spark session
spark = SparkSession.builder \
    .appName("EventStream360-Bronze-Streaming") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# 2. Kafka source
df_raw = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "eventstream-sensor-events") \
    .option("startingOffsets", "latest") \
    .load()

# 3. JSON schema
schema = StructType([
    StructField("train_id", StringType()),
    StructField("timestamp", StringType()),
    StructField("speed", DoubleType()),
    StructField("engine_temp", DoubleType())
])

# 4. Parse Kafka JSON value
df_parsed = df_raw.select(
    col("timestamp").alias("kafka_ts"),
    from_json(col("value").cast("string"), schema).alias("json")
).select("json.*")

# 5. Write to Bronze layer
output_path = "../data/bronze/sensor_events"

query = df_parsed.writeStream \
    .format("parquet") \
    .option("checkpointLocation", "../data/bronze/_checkpoint") \
    .option("path", output_path) \
    .outputMode("append") \
    .start()

query.awaitTermination()
