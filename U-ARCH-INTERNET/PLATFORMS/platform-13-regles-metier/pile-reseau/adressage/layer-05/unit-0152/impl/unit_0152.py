from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0152Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0152Result:
    if not key:
        raise ValueError("E_UNIT_0152_INVALID")
    if not value:
        raise ValueError("E_UNIT_0152_INVALID")
    return Unit0152Result(key=key, value=value)
