from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1139Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1139Result:
    if not key:
        raise ValueError("E_UNIT_1139_INVALID")
    if not value:
        raise ValueError("E_UNIT_1139_INVALID")
    return Unit1139Result(key=key, value=value)
