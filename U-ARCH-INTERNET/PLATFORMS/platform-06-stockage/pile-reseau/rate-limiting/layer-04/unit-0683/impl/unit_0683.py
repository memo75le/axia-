from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0683Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0683Result:
    if not key:
        raise ValueError("E_UNIT_0683_INVALID")
    if not value:
        raise ValueError("E_UNIT_0683_INVALID")
    return Unit0683Result(key=key, value=value)
