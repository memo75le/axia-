from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0192Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0192Result:
    if not key:
        raise ValueError("E_UNIT_0192_INVALID")
    if not value:
        raise ValueError("E_UNIT_0192_INVALID")
    return Unit0192Result(key=key, value=value)
