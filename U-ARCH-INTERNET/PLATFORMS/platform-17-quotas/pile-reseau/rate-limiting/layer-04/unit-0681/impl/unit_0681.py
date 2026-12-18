from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0681Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0681Result:
    if not key:
        raise ValueError("E_UNIT_0681_INVALID")
    if not value:
        raise ValueError("E_UNIT_0681_INVALID")
    return Unit0681Result(key=key, value=value)
