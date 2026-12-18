from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0962Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0962Result:
    if not key:
        raise ValueError("E_UNIT_0962_INVALID")
    if not value:
        raise ValueError("E_UNIT_0962_INVALID")
    return Unit0962Result(key=key, value=value)
