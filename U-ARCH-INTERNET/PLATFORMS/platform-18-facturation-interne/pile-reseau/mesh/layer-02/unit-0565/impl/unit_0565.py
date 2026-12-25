from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0565Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0565Result:
    if not key:
        raise ValueError("E_UNIT_0565_INVALID")
    if not value:
        raise ValueError("E_UNIT_0565_INVALID")
    return Unit0565Result(key=key, value=value)
