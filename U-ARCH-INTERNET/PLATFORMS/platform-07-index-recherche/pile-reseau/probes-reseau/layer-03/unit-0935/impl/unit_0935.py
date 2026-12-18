from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0935Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0935Result:
    if not key:
        raise ValueError("E_UNIT_0935_INVALID")
    if not value:
        raise ValueError("E_UNIT_0935_INVALID")
    return Unit0935Result(key=key, value=value)
