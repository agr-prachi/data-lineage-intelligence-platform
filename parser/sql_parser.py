from sqlglot import parse_one
from pathlib import Path


def parse_sql(sql_text: str):
    """
    Parse SQL into a sqlglot AST.
    """
    return parse_one(sql_text)


def get_target_table(file_path: str) -> str:
    return Path(file_path).stem
