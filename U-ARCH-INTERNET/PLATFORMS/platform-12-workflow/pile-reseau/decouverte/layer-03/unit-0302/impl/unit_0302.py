from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0302Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0302Result:
    if not key:
        raise ValueError("E_UNIT_0302_INVALID")
    if not value:
        raise ValueError("E_UNIT_0302_INVALID")
    return Unit0302Result(key=key, value=value)
