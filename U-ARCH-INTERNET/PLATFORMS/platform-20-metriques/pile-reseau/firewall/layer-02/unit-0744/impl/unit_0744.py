from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0744Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0744Result:
    if not key:
        raise ValueError("E_UNIT_0744_INVALID")
    if not value:
        raise ValueError("E_UNIT_0744_INVALID")
    return Unit0744Result(key=key, value=value)
