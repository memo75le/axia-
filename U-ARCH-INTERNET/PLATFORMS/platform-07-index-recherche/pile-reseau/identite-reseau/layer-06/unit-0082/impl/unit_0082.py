from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0082Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0082Result:
    if not key:
        raise ValueError("E_UNIT_0082_INVALID")
    if not value:
        raise ValueError("E_UNIT_0082_INVALID")
    return Unit0082Result(key=key, value=value)
