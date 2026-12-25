from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0585Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0585Result:
    if not key:
        raise ValueError("E_UNIT_0585_INVALID")
    if not value:
        raise ValueError("E_UNIT_0585_INVALID")
    return Unit0585Result(key=key, value=value)
