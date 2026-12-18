from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0629Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0629Result:
    if not key:
        raise ValueError("E_UNIT_0629_INVALID")
    if not value:
        raise ValueError("E_UNIT_0629_INVALID")
    return Unit0629Result(key=key, value=value)
