from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0684Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0684Result:
    if not key:
        raise ValueError("E_UNIT_0684_INVALID")
    if not value:
        raise ValueError("E_UNIT_0684_INVALID")
    return Unit0684Result(key=key, value=value)
