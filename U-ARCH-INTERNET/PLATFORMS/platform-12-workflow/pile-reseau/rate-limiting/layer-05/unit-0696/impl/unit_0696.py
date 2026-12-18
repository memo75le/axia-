from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0696Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0696Result:
    if not key:
        raise ValueError("E_UNIT_0696_INVALID")
    if not value:
        raise ValueError("E_UNIT_0696_INVALID")
    return Unit0696Result(key=key, value=value)
