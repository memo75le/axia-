from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0092Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0092Result:
    if not key:
        raise ValueError("E_UNIT_0092_INVALID")
    if not value:
        raise ValueError("E_UNIT_0092_INVALID")
    return Unit0092Result(key=key, value=value)
