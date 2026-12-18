from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0618Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0618Result:
    if not key:
        raise ValueError("E_UNIT_0618_INVALID")
    if not value:
        raise ValueError("E_UNIT_0618_INVALID")
    return Unit0618Result(key=key, value=value)
