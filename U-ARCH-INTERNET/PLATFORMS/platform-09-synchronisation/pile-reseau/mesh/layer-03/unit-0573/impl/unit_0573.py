from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0573Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0573Result:
    if not key:
        raise ValueError("E_UNIT_0573_INVALID")
    if not value:
        raise ValueError("E_UNIT_0573_INVALID")
    return Unit0573Result(key=key, value=value)
