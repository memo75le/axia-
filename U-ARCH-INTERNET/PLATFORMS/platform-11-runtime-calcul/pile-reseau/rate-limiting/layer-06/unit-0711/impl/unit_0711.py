from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0711Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0711Result:
    if not key:
        raise ValueError("E_UNIT_0711_INVALID")
    if not value:
        raise ValueError("E_UNIT_0711_INVALID")
    return Unit0711Result(key=key, value=value)
