from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0323Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0323Result:
    if not key:
        raise ValueError("E_UNIT_0323_INVALID")
    if not value:
        raise ValueError("E_UNIT_0323_INVALID")
    return Unit0323Result(key=key, value=value)
