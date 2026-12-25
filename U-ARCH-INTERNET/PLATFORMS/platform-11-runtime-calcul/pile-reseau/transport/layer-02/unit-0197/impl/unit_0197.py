from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0197Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0197Result:
    if not key:
        raise ValueError("E_UNIT_0197_INVALID")
    if not value:
        raise ValueError("E_UNIT_0197_INVALID")
    return Unit0197Result(key=key, value=value)
