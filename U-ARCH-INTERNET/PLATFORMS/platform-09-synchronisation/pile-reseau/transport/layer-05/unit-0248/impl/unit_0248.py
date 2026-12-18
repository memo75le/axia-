from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0248Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0248Result:
    if not key:
        raise ValueError("E_UNIT_0248_INVALID")
    if not value:
        raise ValueError("E_UNIT_0248_INVALID")
    return Unit0248Result(key=key, value=value)
