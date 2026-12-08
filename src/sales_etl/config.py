import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    input_path: str
    output_path: str
    master: str | None = None

    @classmethod
    def from_env(cls):
        values = {key: os.getenv(key, "").strip() for key in
                  ("SALES_INPUT_PATH", "SALES_OUTPUT_PATH")}
        if not all(values.values()):
            raise ValueError("SALES_INPUT_PATH and SALES_OUTPUT_PATH are required")
        if values["SALES_INPUT_PATH"].rstrip("/") == values["SALES_OUTPUT_PATH"].rstrip("/"):
            raise ValueError("Input and output must differ")
        return cls(*values.values(), os.getenv("SPARK_MASTER") or None)
