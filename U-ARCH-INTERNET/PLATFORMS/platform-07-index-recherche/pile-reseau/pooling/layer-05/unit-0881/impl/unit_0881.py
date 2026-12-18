from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0881Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0881Result:
    if not key:
        raise ValueError("E_UNIT_0881_INVALID")
    if not value:
        raise ValueError("E_UNIT_0881_INVALID")
    return Unit0881Result(key=key, value=value)
