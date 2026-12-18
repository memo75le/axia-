from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0947Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0947Result:
    if not key:
        raise ValueError("E_UNIT_0947_INVALID")
    if not value:
        raise ValueError("E_UNIT_0947_INVALID")
    return Unit0947Result(key=key, value=value)
