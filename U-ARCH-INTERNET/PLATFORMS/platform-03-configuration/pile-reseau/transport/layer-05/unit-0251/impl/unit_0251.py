from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0251Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0251Result:
    if not key:
        raise ValueError("E_UNIT_0251_INVALID")
    if not value:
        raise ValueError("E_UNIT_0251_INVALID")
    return Unit0251Result(key=key, value=value)
