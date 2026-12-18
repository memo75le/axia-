from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0537Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0537Result:
    if not key:
        raise ValueError("E_UNIT_0537_INVALID")
    if not value:
        raise ValueError("E_UNIT_0537_INVALID")
    return Unit0537Result(key=key, value=value)
