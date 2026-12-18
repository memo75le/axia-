from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0751Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0751Result:
    if not key:
        raise ValueError("E_UNIT_0751_INVALID")
    if not value:
        raise ValueError("E_UNIT_0751_INVALID")
    return Unit0751Result(key=key, value=value)
