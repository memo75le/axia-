from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0378Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0378Result:
    if not key:
        raise ValueError("E_UNIT_0378_INVALID")
    if not value:
        raise ValueError("E_UNIT_0378_INVALID")
    return Unit0378Result(key=key, value=value)
