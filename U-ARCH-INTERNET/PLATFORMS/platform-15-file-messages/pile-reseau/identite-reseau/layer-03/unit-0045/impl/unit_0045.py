from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0045Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0045Result:
    if not key:
        raise ValueError("E_UNIT_0045_INVALID")
    if not value:
        raise ValueError("E_UNIT_0045_INVALID")
    return Unit0045Result(key=key, value=value)
