from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0255Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0255Result:
    if not key:
        raise ValueError("E_UNIT_0255_INVALID")
    if not value:
        raise ValueError("E_UNIT_0255_INVALID")
    return Unit0255Result(key=key, value=value)
