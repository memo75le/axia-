from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0831Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0831Result:
    if not key:
        raise ValueError("E_UNIT_0831_INVALID")
    if not value:
        raise ValueError("E_UNIT_0831_INVALID")
    return Unit0831Result(key=key, value=value)
