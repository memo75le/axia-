from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0195Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0195Result:
    if not key:
        raise ValueError("E_UNIT_0195_INVALID")
    if not value:
        raise ValueError("E_UNIT_0195_INVALID")
    return Unit0195Result(key=key, value=value)
