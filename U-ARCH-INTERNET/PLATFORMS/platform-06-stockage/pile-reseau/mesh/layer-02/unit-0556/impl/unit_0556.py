from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0556Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0556Result:
    if not key:
        raise ValueError("E_UNIT_0556_INVALID")
    if not value:
        raise ValueError("E_UNIT_0556_INVALID")
    return Unit0556Result(key=key, value=value)
