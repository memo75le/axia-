from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0770Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0770Result:
    if not key:
        raise ValueError("E_UNIT_0770_INVALID")
    if not value:
        raise ValueError("E_UNIT_0770_INVALID")
    return Unit0770Result(key=key, value=value)
