from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0800Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0800Result:
    if not key:
        raise ValueError("E_UNIT_0800_INVALID")
    if not value:
        raise ValueError("E_UNIT_0800_INVALID")
    return Unit0800Result(key=key, value=value)
