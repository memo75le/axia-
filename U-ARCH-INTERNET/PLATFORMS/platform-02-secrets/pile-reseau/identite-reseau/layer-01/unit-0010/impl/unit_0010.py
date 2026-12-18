from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0010Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0010Result:
    if not key:
        raise ValueError("E_UNIT_0010_INVALID")
    if not value:
        raise ValueError("E_UNIT_0010_INVALID")
    return Unit0010Result(key=key, value=value)
