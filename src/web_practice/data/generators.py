from datetime import datetime, timezone
from typing import Dict


def telemetry_payload(glucose_value: float) -> Dict:
    """Генератор payload для отправки телеметрии."""
    return {
        "glucose_value": glucose_value,
        "glucose_unit": "mmol/L",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def low_glucose_value() -> float:
    """Низкое значение глюкозы (ниже нормы)."""
    return 3.0


def normal_glucose_value() -> float:
    """Нормальное значение глюкозы."""
    return 5.5


def high_glucose_value() -> float:
    """Высокое значение глюкозы (выше нормы)."""
    return 15.0


def boundary_low_glucose() -> float:
    """Граничное низкое значение (минимально допустимое)."""
    return 2.0


def boundary_high_glucose() -> float:
    """Граничное высокое значение (максимально допустимое)."""
    return 20.0