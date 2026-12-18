from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0609Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0609Result:
    if not key:
        raise ValueError("E_UNIT_0609_INVALID")
    if not value:
        raise ValueError("E_UNIT_0609_INVALID")
    return Unit0609Result(key=key, value=value)
