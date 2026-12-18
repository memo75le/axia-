from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0436Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0436Result:
    if not key:
        raise ValueError("E_UNIT_0436_INVALID")
    if not value:
        raise ValueError("E_UNIT_0436_INVALID")
    return Unit0436Result(key=key, value=value)
