from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0085Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0085Result:
    if not key:
        raise ValueError("E_UNIT_0085_INVALID")
    if not value:
        raise ValueError("E_UNIT_0085_INVALID")
    return Unit0085Result(key=key, value=value)
