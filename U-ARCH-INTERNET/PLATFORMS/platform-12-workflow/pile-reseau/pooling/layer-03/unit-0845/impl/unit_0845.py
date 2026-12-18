from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0845Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0845Result:
    if not key:
        raise ValueError("E_UNIT_0845_INVALID")
    if not value:
        raise ValueError("E_UNIT_0845_INVALID")
    return Unit0845Result(key=key, value=value)
