from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0911Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0911Result:
    if not key:
        raise ValueError("E_UNIT_0911_INVALID")
    if not value:
        raise ValueError("E_UNIT_0911_INVALID")
    return Unit0911Result(key=key, value=value)
