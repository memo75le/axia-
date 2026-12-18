from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0660Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0660Result:
    if not key:
        raise ValueError("E_UNIT_0660_INVALID")
    if not value:
        raise ValueError("E_UNIT_0660_INVALID")
    return Unit0660Result(key=key, value=value)
