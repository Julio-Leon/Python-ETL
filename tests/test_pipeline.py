from decimal import Decimal
import pytest

def test_revenue(spark):
    from sales_etl.pipeline import transform
    df = spark.createDataFrame([(" Bikes ", "2", "10.50"), ("Bikes", "1", "5"), ("Gear", "3", "4")],
                               ["category", "quantity", "unit_price"])
    result = {r.category: r.revenue for r in transform(df).collect()}
    assert result == {"Bikes": Decimal("26.00"), "Gear": Decimal("12.00")}

def test_bad_input(spark):
    from sales_etl.pipeline import transform
    df = spark.createDataFrame([("Bikes", "oops", "10")], ["category", "quantity", "unit_price"])
    with pytest.raises(ValueError, match="Invalid sales row"):
        transform(df)

def test_missing_columns(spark):
    from sales_etl.pipeline import transform
    df = spark.createDataFrame([("Bikes",)], ["category"])
    with pytest.raises(ValueError, match="Missing required"):
        transform(df)
