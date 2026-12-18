from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0896Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0896Result:
    if not key:
        raise ValueError("E_UNIT_0896_INVALID")
    if not value:
        raise ValueError("E_UNIT_0896_INVALID")
    return Unit0896Result(key=key, value=value)
