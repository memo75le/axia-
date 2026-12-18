from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0620Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0620Result:
    if not key:
        raise ValueError("E_UNIT_0620_INVALID")
    if not value:
        raise ValueError("E_UNIT_0620_INVALID")
    return Unit0620Result(key=key, value=value)
