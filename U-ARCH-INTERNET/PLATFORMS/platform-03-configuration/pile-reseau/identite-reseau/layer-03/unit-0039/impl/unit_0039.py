from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0039Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0039Result:
    if not key:
        raise ValueError("E_UNIT_0039_INVALID")
    if not value:
        raise ValueError("E_UNIT_0039_INVALID")
    return Unit0039Result(key=key, value=value)
