from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0222Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0222Result:
    if not key:
        raise ValueError("E_UNIT_0222_INVALID")
    if not value:
        raise ValueError("E_UNIT_0222_INVALID")
    return Unit0222Result(key=key, value=value)
