from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0765Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0765Result:
    if not key:
        raise ValueError("E_UNIT_0765_INVALID")
    if not value:
        raise ValueError("E_UNIT_0765_INVALID")
    return Unit0765Result(key=key, value=value)
