from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0653Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0653Result:
    if not key:
        raise ValueError("E_UNIT_0653_INVALID")
    if not value:
        raise ValueError("E_UNIT_0653_INVALID")
    return Unit0653Result(key=key, value=value)
