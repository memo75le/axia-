from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0773Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0773Result:
    if not key:
        raise ValueError("E_UNIT_0773_INVALID")
    if not value:
        raise ValueError("E_UNIT_0773_INVALID")
    return Unit0773Result(key=key, value=value)
