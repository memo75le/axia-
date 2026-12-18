from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0922Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0922Result:
    if not key:
        raise ValueError("E_UNIT_0922_INVALID")
    if not value:
        raise ValueError("E_UNIT_0922_INVALID")
    return Unit0922Result(key=key, value=value)
