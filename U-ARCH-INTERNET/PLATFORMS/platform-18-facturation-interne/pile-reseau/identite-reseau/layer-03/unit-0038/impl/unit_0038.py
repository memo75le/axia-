from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0038Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0038Result:
    if not key:
        raise ValueError("E_UNIT_0038_INVALID")
    if not value:
        raise ValueError("E_UNIT_0038_INVALID")
    return Unit0038Result(key=key, value=value)
