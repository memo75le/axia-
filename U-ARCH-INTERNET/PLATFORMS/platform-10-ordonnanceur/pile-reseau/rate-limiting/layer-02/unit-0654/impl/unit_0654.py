from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0654Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0654Result:
    if not key:
        raise ValueError("E_UNIT_0654_INVALID")
    if not value:
        raise ValueError("E_UNIT_0654_INVALID")
    return Unit0654Result(key=key, value=value)
