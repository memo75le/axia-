from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0809Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0809Result:
    if not key:
        raise ValueError("E_UNIT_0809_INVALID")
    if not value:
        raise ValueError("E_UNIT_0809_INVALID")
    return Unit0809Result(key=key, value=value)
