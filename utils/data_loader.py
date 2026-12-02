import csv
import json
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _resolve_path(relative_path: str | Path) -> Path:
    path = Path(relative_path)
    return path if path.is_absolute() else PROJECT_ROOT / path


def load_login_data(file_path: str | Path = "data/login_data.csv") -> list[dict[str, str]]:
    """Carga los casos de prueba de login desde un archivo CSV."""
    resolved = _resolve_path(file_path)
    with resolved.open(mode="r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            {
                "username": row.get("username", ""),
                "password": row.get("password", ""),
                "expected_result": row.get("expected_result", ""),
                "expected_error": row.get("expected_error", ""),
            }
            for row in reader
        ]


def load_checkout_data(file_path: str | Path = "data/checkout_data.json") -> dict[str, Any]:
    """Carga los datos de productos y comprador para checkout desde un archivo JSON."""
    resolved = _resolve_path(file_path)
    with resolved.open(mode="r", encoding="utf-8") as json_file:
        return json.load(json_file)
