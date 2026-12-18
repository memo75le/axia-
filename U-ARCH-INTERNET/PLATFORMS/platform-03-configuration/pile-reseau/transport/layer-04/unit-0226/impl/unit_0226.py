from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0226Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0226Result:
    if not key:
        raise ValueError("E_UNIT_0226_INVALID")
    if not value:
        raise ValueError("E_UNIT_0226_INVALID")
    return Unit0226Result(key=key, value=value)
