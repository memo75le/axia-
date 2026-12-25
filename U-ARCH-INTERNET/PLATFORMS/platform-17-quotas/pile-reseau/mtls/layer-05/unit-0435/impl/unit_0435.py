from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0435Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0435Result:
    if not key:
        raise ValueError("E_UNIT_0435_INVALID")
    if not value:
        raise ValueError("E_UNIT_0435_INVALID")
    return Unit0435Result(key=key, value=value)
