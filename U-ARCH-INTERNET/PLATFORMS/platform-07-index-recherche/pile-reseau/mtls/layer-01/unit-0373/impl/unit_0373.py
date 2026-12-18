from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0373Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0373Result:
    if not key:
        raise ValueError("E_UNIT_0373_INVALID")
    if not value:
        raise ValueError("E_UNIT_0373_INVALID")
    return Unit0373Result(key=key, value=value)
