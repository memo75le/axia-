from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0650Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0650Result:
    if not key:
        raise ValueError("E_UNIT_0650_INVALID")
    if not value:
        raise ValueError("E_UNIT_0650_INVALID")
    return Unit0650Result(key=key, value=value)
