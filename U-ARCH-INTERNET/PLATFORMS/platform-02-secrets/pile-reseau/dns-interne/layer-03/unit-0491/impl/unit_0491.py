from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0491Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0491Result:
    if not key:
        raise ValueError("E_UNIT_0491_INVALID")
    if not value:
        raise ValueError("E_UNIT_0491_INVALID")
    return Unit0491Result(key=key, value=value)
