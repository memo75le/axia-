from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0496Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0496Result:
    if not key:
        raise ValueError("E_UNIT_0496_INVALID")
    if not value:
        raise ValueError("E_UNIT_0496_INVALID")
    return Unit0496Result(key=key, value=value)
