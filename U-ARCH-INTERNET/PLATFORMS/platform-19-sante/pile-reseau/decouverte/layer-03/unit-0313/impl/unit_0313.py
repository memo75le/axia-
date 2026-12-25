from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0313Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0313Result:
    if not key:
        raise ValueError("E_UNIT_0313_INVALID")
    if not value:
        raise ValueError("E_UNIT_0313_INVALID")
    return Unit0313Result(key=key, value=value)
