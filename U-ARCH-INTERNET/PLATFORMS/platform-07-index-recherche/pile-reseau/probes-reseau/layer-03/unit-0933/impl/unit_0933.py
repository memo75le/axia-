from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0933Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0933Result:
    if not key:
        raise ValueError("E_UNIT_0933_INVALID")
    if not value:
        raise ValueError("E_UNIT_0933_INVALID")
    return Unit0933Result(key=key, value=value)
