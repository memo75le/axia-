from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0786Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0786Result:
    if not key:
        raise ValueError("E_UNIT_0786_INVALID")
    if not value:
        raise ValueError("E_UNIT_0786_INVALID")
    return Unit0786Result(key=key, value=value)
