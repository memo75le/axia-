from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0968Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0968Result:
    if not key:
        raise ValueError("E_UNIT_0968_INVALID")
    if not value:
        raise ValueError("E_UNIT_0968_INVALID")
    return Unit0968Result(key=key, value=value)
