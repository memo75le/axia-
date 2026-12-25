from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0967Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0967Result:
    if not key:
        raise ValueError("E_UNIT_0967_INVALID")
    if not value:
        raise ValueError("E_UNIT_0967_INVALID")
    return Unit0967Result(key=key, value=value)
