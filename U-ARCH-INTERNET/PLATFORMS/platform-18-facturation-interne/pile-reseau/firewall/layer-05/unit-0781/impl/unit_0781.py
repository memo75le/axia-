from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0781Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0781Result:
    if not key:
        raise ValueError("E_UNIT_0781_INVALID")
    if not value:
        raise ValueError("E_UNIT_0781_INVALID")
    return Unit0781Result(key=key, value=value)
