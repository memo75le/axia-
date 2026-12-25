from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0127Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0127Result:
    if not key:
        raise ValueError("E_UNIT_0127_INVALID")
    if not value:
        raise ValueError("E_UNIT_0127_INVALID")
    return Unit0127Result(key=key, value=value)
