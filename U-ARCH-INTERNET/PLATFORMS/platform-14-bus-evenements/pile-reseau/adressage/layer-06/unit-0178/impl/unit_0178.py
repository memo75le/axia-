from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0178Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0178Result:
    if not key:
        raise ValueError("E_UNIT_0178_INVALID")
    if not value:
        raise ValueError("E_UNIT_0178_INVALID")
    return Unit0178Result(key=key, value=value)
