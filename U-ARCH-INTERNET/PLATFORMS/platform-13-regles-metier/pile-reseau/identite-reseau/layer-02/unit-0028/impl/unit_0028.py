from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0028Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0028Result:
    if not key:
        raise ValueError("E_UNIT_0028_INVALID")
    if not value:
        raise ValueError("E_UNIT_0028_INVALID")
    return Unit0028Result(key=key, value=value)
