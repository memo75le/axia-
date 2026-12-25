from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0139Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0139Result:
    if not key:
        raise ValueError("E_UNIT_0139_INVALID")
    if not value:
        raise ValueError("E_UNIT_0139_INVALID")
    return Unit0139Result(key=key, value=value)
