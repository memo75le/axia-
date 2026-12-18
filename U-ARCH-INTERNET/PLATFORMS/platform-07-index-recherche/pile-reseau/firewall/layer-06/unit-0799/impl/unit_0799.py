from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0799Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0799Result:
    if not key:
        raise ValueError("E_UNIT_0799_INVALID")
    if not value:
        raise ValueError("E_UNIT_0799_INVALID")
    return Unit0799Result(key=key, value=value)
