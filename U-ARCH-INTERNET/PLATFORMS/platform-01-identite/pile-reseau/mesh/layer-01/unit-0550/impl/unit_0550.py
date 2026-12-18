from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0550Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0550Result:
    if not key:
        raise ValueError("E_UNIT_0550_INVALID")
    if not value:
        raise ValueError("E_UNIT_0550_INVALID")
    return Unit0550Result(key=key, value=value)
