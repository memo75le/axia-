from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0026Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0026Result:
    if not key:
        raise ValueError("E_UNIT_0026_INVALID")
    if not value:
        raise ValueError("E_UNIT_0026_INVALID")
    return Unit0026Result(key=key, value=value)
