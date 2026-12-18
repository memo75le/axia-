from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0604Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0604Result:
    if not key:
        raise ValueError("E_UNIT_0604_INVALID")
    if not value:
        raise ValueError("E_UNIT_0604_INVALID")
    return Unit0604Result(key=key, value=value)
