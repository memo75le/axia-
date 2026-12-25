from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0130Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0130Result:
    if not key:
        raise ValueError("E_UNIT_0130_INVALID")
    if not value:
        raise ValueError("E_UNIT_0130_INVALID")
    return Unit0130Result(key=key, value=value)
