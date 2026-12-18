from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0806Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0806Result:
    if not key:
        raise ValueError("E_UNIT_0806_INVALID")
    if not value:
        raise ValueError("E_UNIT_0806_INVALID")
    return Unit0806Result(key=key, value=value)
