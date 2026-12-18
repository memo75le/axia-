from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0615Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0615Result:
    if not key:
        raise ValueError("E_UNIT_0615_INVALID")
    if not value:
        raise ValueError("E_UNIT_0615_INVALID")
    return Unit0615Result(key=key, value=value)
