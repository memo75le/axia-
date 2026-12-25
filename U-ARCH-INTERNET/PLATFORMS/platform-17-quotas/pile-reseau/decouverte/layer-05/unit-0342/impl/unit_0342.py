from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0342Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0342Result:
    if not key:
        raise ValueError("E_UNIT_0342_INVALID")
    if not value:
        raise ValueError("E_UNIT_0342_INVALID")
    return Unit0342Result(key=key, value=value)
