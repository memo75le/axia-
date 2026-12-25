from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0334Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0334Result:
    if not key:
        raise ValueError("E_UNIT_0334_INVALID")
    if not value:
        raise ValueError("E_UNIT_0334_INVALID")
    return Unit0334Result(key=key, value=value)
