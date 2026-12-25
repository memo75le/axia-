from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0084Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0084Result:
    if not key:
        raise ValueError("E_UNIT_0084_INVALID")
    if not value:
        raise ValueError("E_UNIT_0084_INVALID")
    return Unit0084Result(key=key, value=value)
