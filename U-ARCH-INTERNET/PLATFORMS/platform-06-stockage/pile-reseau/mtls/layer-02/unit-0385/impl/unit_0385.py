from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0385Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0385Result:
    if not key:
        raise ValueError("E_UNIT_0385_INVALID")
    if not value:
        raise ValueError("E_UNIT_0385_INVALID")
    return Unit0385Result(key=key, value=value)
