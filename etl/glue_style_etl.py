from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("GlueStyleETL") \
    .getOrCreate()

# Simulating S3 input
df = spark.read.csv("data/sales_raw.csv", header=True, inferSchema=True)

# Glue-style transformations
df_clean = df.dropna()
df_final = df_clean.withColumn(
    "total_amount", col("price") * col("quantity")
)

# Show result (simulating Redshift load)
df_final.show()
