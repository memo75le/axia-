from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0077Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0077Result:
    if not key:
        raise ValueError("E_UNIT_0077_INVALID")
    if not value:
        raise ValueError("E_UNIT_0077_INVALID")
    return Unit0077Result(key=key, value=value)
