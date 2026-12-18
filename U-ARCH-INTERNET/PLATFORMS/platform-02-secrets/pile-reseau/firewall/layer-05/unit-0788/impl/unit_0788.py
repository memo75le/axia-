from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0788Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0788Result:
    if not key:
        raise ValueError("E_UNIT_0788_INVALID")
    if not value:
        raise ValueError("E_UNIT_0788_INVALID")
    return Unit0788Result(key=key, value=value)
