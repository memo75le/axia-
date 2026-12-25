from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0398Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0398Result:
    if not key:
        raise ValueError("E_UNIT_0398_INVALID")
    if not value:
        raise ValueError("E_UNIT_0398_INVALID")
    return Unit0398Result(key=key, value=value)
