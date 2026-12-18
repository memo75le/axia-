from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0759Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0759Result:
    if not key:
        raise ValueError("E_UNIT_0759_INVALID")
    if not value:
        raise ValueError("E_UNIT_0759_INVALID")
    return Unit0759Result(key=key, value=value)
