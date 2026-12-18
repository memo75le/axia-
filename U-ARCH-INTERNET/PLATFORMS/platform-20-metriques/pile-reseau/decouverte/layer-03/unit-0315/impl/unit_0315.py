from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0315Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0315Result:
    if not key:
        raise ValueError("E_UNIT_0315_INVALID")
    if not value:
        raise ValueError("E_UNIT_0315_INVALID")
    return Unit0315Result(key=key, value=value)
