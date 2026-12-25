from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0341Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0341Result:
    if not key:
        raise ValueError("E_UNIT_0341_INVALID")
    if not value:
        raise ValueError("E_UNIT_0341_INVALID")
    return Unit0341Result(key=key, value=value)
