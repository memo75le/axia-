from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0533Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0533Result:
    if not key:
        raise ValueError("E_UNIT_0533_INVALID")
    if not value:
        raise ValueError("E_UNIT_0533_INVALID")
    return Unit0533Result(key=key, value=value)
