from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0743Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0743Result:
    if not key:
        raise ValueError("E_UNIT_0743_INVALID")
    if not value:
        raise ValueError("E_UNIT_0743_INVALID")
    return Unit0743Result(key=key, value=value)
