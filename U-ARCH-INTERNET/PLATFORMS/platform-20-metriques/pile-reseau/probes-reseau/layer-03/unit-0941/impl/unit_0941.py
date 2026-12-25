from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0941Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0941Result:
    if not key:
        raise ValueError("E_UNIT_0941_INVALID")
    if not value:
        raise ValueError("E_UNIT_0941_INVALID")
    return Unit0941Result(key=key, value=value)
