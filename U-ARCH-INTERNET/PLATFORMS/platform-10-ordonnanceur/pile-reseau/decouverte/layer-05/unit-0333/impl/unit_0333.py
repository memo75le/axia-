from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0333Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0333Result:
    if not key:
        raise ValueError("E_UNIT_0333_INVALID")
    if not value:
        raise ValueError("E_UNIT_0333_INVALID")
    return Unit0333Result(key=key, value=value)
