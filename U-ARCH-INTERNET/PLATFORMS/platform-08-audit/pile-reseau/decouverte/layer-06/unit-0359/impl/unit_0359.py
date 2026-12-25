from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0359Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0359Result:
    if not key:
        raise ValueError("E_UNIT_0359_INVALID")
    if not value:
        raise ValueError("E_UNIT_0359_INVALID")
    return Unit0359Result(key=key, value=value)
