from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0670Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0670Result:
    if not key:
        raise ValueError("E_UNIT_0670_INVALID")
    if not value:
        raise ValueError("E_UNIT_0670_INVALID")
    return Unit0670Result(key=key, value=value)
