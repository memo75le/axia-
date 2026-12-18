from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0316Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0316Result:
    if not key:
        raise ValueError("E_UNIT_0316_INVALID")
    if not value:
        raise ValueError("E_UNIT_0316_INVALID")
    return Unit0316Result(key=key, value=value)
