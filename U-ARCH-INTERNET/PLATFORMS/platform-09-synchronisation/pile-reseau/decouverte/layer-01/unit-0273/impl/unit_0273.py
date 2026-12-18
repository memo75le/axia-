from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0273Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0273Result:
    if not key:
        raise ValueError("E_UNIT_0273_INVALID")
    if not value:
        raise ValueError("E_UNIT_0273_INVALID")
    return Unit0273Result(key=key, value=value)
