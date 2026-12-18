from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0056Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0056Result:
    if not key:
        raise ValueError("E_UNIT_0056_INVALID")
    if not value:
        raise ValueError("E_UNIT_0056_INVALID")
    return Unit0056Result(key=key, value=value)
