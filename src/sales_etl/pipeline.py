from pyspark.sql import functions as F

def transform(df):
    required = {"category", "quantity", "unit_price"}
    if not required.issubset(df.columns):
        raise ValueError("Missing required sales columns")
    clean = df.select(
        F.trim("category").alias("category"),
        F.expr("try_cast(quantity as bigint)").alias("quantity"),
        F.expr("try_cast(unit_price as decimal(18,2))").alias("unit_price"),
    )
    bad = clean.filter(
        F.col("category").isNull() | (F.col("category") == "") |
        F.col("quantity").isNull() | (F.col("quantity") <= 0) |
        F.col("unit_price").isNull() | (F.col("unit_price") < 0)
    )
    if bad.limit(1).count():
        raise ValueError("Invalid sales row")
    return clean.groupBy("category").agg(
        F.sum(F.col("quantity") * F.col("unit_price")).alias("revenue")
    )

def run(spark, config):
    df = spark.read.option("header", True).option("mode", "FAILFAST").csv(config.input_path)
    transform(df).write.mode("errorifexists").parquet(config.output_path)
