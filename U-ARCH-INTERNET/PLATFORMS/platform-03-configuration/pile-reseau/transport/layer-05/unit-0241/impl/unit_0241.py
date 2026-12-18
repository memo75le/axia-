from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0241Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0241Result:
    if not key:
        raise ValueError("E_UNIT_0241_INVALID")
    if not value:
        raise ValueError("E_UNIT_0241_INVALID")
    return Unit0241Result(key=key, value=value)
