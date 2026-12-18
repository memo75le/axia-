from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0780Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0780Result:
    if not key:
        raise ValueError("E_UNIT_0780_INVALID")
    if not value:
        raise ValueError("E_UNIT_0780_INVALID")
    return Unit0780Result(key=key, value=value)
