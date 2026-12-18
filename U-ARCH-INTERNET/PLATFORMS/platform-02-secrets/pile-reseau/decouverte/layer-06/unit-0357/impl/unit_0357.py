from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0357Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0357Result:
    if not key:
        raise ValueError("E_UNIT_0357_INVALID")
    if not value:
        raise ValueError("E_UNIT_0357_INVALID")
    return Unit0357Result(key=key, value=value)
