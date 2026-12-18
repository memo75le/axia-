from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0018Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0018Result:
    if not key:
        raise ValueError("E_UNIT_0018_INVALID")
    if not value:
        raise ValueError("E_UNIT_0018_INVALID")
    return Unit0018Result(key=key, value=value)
