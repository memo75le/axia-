from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0059Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0059Result:
    if not key:
        raise ValueError("E_UNIT_0059_INVALID")
    if not value:
        raise ValueError("E_UNIT_0059_INVALID")
    return Unit0059Result(key=key, value=value)
