from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0480Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0480Result:
    if not key:
        raise ValueError("E_UNIT_0480_INVALID")
    if not value:
        raise ValueError("E_UNIT_0480_INVALID")
    return Unit0480Result(key=key, value=value)
