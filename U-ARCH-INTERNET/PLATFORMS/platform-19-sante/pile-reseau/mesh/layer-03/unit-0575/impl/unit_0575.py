from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0575Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0575Result:
    if not key:
        raise ValueError("E_UNIT_0575_INVALID")
    if not value:
        raise ValueError("E_UNIT_0575_INVALID")
    return Unit0575Result(key=key, value=value)
