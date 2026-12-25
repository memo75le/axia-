from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0812Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0812Result:
    if not key:
        raise ValueError("E_UNIT_0812_INVALID")
    if not value:
        raise ValueError("E_UNIT_0812_INVALID")
    return Unit0812Result(key=key, value=value)
