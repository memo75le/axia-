from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0289Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0289Result:
    if not key:
        raise ValueError("E_UNIT_0289_INVALID")
    if not value:
        raise ValueError("E_UNIT_0289_INVALID")
    return Unit0289Result(key=key, value=value)
