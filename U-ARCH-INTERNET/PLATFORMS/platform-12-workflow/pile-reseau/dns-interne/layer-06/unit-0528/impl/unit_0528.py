from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0528Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0528Result:
    if not key:
        raise ValueError("E_UNIT_0528_INVALID")
    if not value:
        raise ValueError("E_UNIT_0528_INVALID")
    return Unit0528Result(key=key, value=value)
