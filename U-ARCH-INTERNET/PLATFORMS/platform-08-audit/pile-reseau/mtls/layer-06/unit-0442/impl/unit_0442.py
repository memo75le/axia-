from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0442Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0442Result:
    if not key:
        raise ValueError("E_UNIT_0442_INVALID")
    if not value:
        raise ValueError("E_UNIT_0442_INVALID")
    return Unit0442Result(key=key, value=value)
