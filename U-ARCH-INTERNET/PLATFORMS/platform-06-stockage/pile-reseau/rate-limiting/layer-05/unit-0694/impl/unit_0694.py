from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0694Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0694Result:
    if not key:
        raise ValueError("E_UNIT_0694_INVALID")
    if not value:
        raise ValueError("E_UNIT_0694_INVALID")
    return Unit0694Result(key=key, value=value)
