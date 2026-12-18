from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0136Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0136Result:
    if not key:
        raise ValueError("E_UNIT_0136_INVALID")
    if not value:
        raise ValueError("E_UNIT_0136_INVALID")
    return Unit0136Result(key=key, value=value)
