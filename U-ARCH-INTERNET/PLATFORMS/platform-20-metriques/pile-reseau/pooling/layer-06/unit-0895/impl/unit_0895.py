from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0895Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0895Result:
    if not key:
        raise ValueError("E_UNIT_0895_INVALID")
    if not value:
        raise ValueError("E_UNIT_0895_INVALID")
    return Unit0895Result(key=key, value=value)
