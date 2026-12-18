from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0903Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0903Result:
    if not key:
        raise ValueError("E_UNIT_0903_INVALID")
    if not value:
        raise ValueError("E_UNIT_0903_INVALID")
    return Unit0903Result(key=key, value=value)
