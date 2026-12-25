from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0014Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0014Result:
    if not key:
        raise ValueError("E_UNIT_0014_INVALID")
    if not value:
        raise ValueError("E_UNIT_0014_INVALID")
    return Unit0014Result(key=key, value=value)
