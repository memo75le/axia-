from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0906Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0906Result:
    if not key:
        raise ValueError("E_UNIT_0906_INVALID")
    if not value:
        raise ValueError("E_UNIT_0906_INVALID")
    return Unit0906Result(key=key, value=value)
