from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0207Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0207Result:
    if not key:
        raise ValueError("E_UNIT_0207_INVALID")
    if not value:
        raise ValueError("E_UNIT_0207_INVALID")
    return Unit0207Result(key=key, value=value)
