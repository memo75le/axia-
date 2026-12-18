from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0421Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0421Result:
    if not key:
        raise ValueError("E_UNIT_0421_INVALID")
    if not value:
        raise ValueError("E_UNIT_0421_INVALID")
    return Unit0421Result(key=key, value=value)
