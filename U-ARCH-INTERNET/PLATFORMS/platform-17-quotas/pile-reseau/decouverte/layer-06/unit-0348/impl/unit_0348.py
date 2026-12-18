from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0348Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0348Result:
    if not key:
        raise ValueError("E_UNIT_0348_INVALID")
    if not value:
        raise ValueError("E_UNIT_0348_INVALID")
    return Unit0348Result(key=key, value=value)
