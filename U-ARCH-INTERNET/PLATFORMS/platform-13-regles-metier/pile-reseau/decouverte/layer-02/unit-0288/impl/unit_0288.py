from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0288Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0288Result:
    if not key:
        raise ValueError("E_UNIT_0288_INVALID")
    if not value:
        raise ValueError("E_UNIT_0288_INVALID")
    return Unit0288Result(key=key, value=value)
