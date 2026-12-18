from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0605Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0605Result:
    if not key:
        raise ValueError("E_UNIT_0605_INVALID")
    if not value:
        raise ValueError("E_UNIT_0605_INVALID")
    return Unit0605Result(key=key, value=value)
