from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0857Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0857Result:
    if not key:
        raise ValueError("E_UNIT_0857_INVALID")
    if not value:
        raise ValueError("E_UNIT_0857_INVALID")
    return Unit0857Result(key=key, value=value)
