from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0424Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0424Result:
    if not key:
        raise ValueError("E_UNIT_0424_INVALID")
    if not value:
        raise ValueError("E_UNIT_0424_INVALID")
    return Unit0424Result(key=key, value=value)
