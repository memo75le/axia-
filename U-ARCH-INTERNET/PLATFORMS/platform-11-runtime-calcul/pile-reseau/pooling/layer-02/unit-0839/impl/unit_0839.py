from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0839Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0839Result:
    if not key:
        raise ValueError("E_UNIT_0839_INVALID")
    if not value:
        raise ValueError("E_UNIT_0839_INVALID")
    return Unit0839Result(key=key, value=value)
