from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0512Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0512Result:
    if not key:
        raise ValueError("E_UNIT_0512_INVALID")
    if not value:
        raise ValueError("E_UNIT_0512_INVALID")
    return Unit0512Result(key=key, value=value)
