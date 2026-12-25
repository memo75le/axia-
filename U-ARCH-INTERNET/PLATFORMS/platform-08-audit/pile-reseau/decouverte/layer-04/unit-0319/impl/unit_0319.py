from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0319Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0319Result:
    if not key:
        raise ValueError("E_UNIT_0319_INVALID")
    if not value:
        raise ValueError("E_UNIT_0319_INVALID")
    return Unit0319Result(key=key, value=value)
