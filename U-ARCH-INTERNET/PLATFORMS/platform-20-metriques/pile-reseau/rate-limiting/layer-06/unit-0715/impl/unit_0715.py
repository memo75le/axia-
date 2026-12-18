from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0715Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0715Result:
    if not key:
        raise ValueError("E_UNIT_0715_INVALID")
    if not value:
        raise ValueError("E_UNIT_0715_INVALID")
    return Unit0715Result(key=key, value=value)
