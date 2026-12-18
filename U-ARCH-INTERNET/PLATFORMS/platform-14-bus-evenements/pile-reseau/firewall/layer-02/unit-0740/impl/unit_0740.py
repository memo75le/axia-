from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0740Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0740Result:
    if not key:
        raise ValueError("E_UNIT_0740_INVALID")
    if not value:
        raise ValueError("E_UNIT_0740_INVALID")
    return Unit0740Result(key=key, value=value)
