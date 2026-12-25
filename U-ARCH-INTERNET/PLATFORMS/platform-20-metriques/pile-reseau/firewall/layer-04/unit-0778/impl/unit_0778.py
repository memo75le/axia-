from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0778Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0778Result:
    if not key:
        raise ValueError("E_UNIT_0778_INVALID")
    if not value:
        raise ValueError("E_UNIT_0778_INVALID")
    return Unit0778Result(key=key, value=value)
