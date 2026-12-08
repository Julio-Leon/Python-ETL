import logging
from .config import Config
from .logging_config import configure_logging

def main():
    configure_logging()
    log = logging.getLogger("sales_etl")
    try:
        config = Config.from_env()
    except ValueError:
        log.exception("invalid_configuration")
        return 2
    spark = None
    status = 0
    try:
        from pyspark.sql import SparkSession
        from .pipeline import run
        builder = SparkSession.builder.appName("sales-etl")
        if config.master:
            builder = builder.master(config.master)
        spark = builder.getOrCreate()
        log.info("pipeline_started")
        run(spark, config)
        log.info("pipeline_completed")
    except Exception:
        log.exception("pipeline_failed")
        status = 1
    finally:
        if spark is not None:
            try:
                spark.stop()
            except Exception:
                log.exception("spark_cleanup_failed")
                status = 1
    return status

if __name__ == "__main__":
    raise SystemExit(main())
