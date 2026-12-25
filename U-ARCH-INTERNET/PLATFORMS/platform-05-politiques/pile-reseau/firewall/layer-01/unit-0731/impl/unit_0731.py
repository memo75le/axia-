from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0731Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0731Result:
    if not key:
        raise ValueError("E_UNIT_0731_INVALID")
    if not value:
        raise ValueError("E_UNIT_0731_INVALID")
    return Unit0731Result(key=key, value=value)
