import json
import logging
import pytest
from sales_etl.config import Config
from sales_etl.__main__ import main
from sales_etl.logging_config import JsonFormatter

def test_config(monkeypatch):
    monkeypatch.setenv("SALES_INPUT_PATH", "raw.csv")
    monkeypatch.setenv("SALES_OUTPUT_PATH", "gold")
    monkeypatch.setenv("SPARK_MASTER", "local[2]")
    assert Config.from_env() == Config("raw.csv", "gold", "local[2]")

def test_missing_config(monkeypatch):
    monkeypatch.delenv("SALES_INPUT_PATH", raising=False)
    with pytest.raises(ValueError):
        Config.from_env()

def test_same_path(monkeypatch):
    monkeypatch.setenv("SALES_INPUT_PATH", "same")
    monkeypatch.setenv("SALES_OUTPUT_PATH", "same/")
    with pytest.raises(ValueError):
        Config.from_env()

def test_exit_code(monkeypatch):
    monkeypatch.delenv("SALES_INPUT_PATH", raising=False)
    assert main() == 2

def test_json_logging():
    record = logging.LogRecord("etl", logging.INFO, "", 0, "started", (), None)
    data = json.loads(JsonFormatter().format(record))
    assert data["event"] == "started" and data["level"] == "INFO"
