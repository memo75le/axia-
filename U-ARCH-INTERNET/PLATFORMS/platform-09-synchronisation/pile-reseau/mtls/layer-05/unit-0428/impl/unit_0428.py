from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0428Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0428Result:
    if not key:
        raise ValueError("E_UNIT_0428_INVALID")
    if not value:
        raise ValueError("E_UNIT_0428_INVALID")
    return Unit0428Result(key=key, value=value)
