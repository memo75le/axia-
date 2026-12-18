from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0155Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0155Result:
    if not key:
        raise ValueError("E_UNIT_0155_INVALID")
    if not value:
        raise ValueError("E_UNIT_0155_INVALID")
    return Unit0155Result(key=key, value=value)
