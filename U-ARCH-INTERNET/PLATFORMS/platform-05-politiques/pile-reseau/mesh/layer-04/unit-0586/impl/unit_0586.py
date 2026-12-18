from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0586Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0586Result:
    if not key:
        raise ValueError("E_UNIT_0586_INVALID")
    if not value:
        raise ValueError("E_UNIT_0586_INVALID")
    return Unit0586Result(key=key, value=value)
