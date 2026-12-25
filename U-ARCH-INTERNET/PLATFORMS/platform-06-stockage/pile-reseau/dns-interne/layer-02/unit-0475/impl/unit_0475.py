from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0475Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0475Result:
    if not key:
        raise ValueError("E_UNIT_0475_INVALID")
    if not value:
        raise ValueError("E_UNIT_0475_INVALID")
    return Unit0475Result(key=key, value=value)
