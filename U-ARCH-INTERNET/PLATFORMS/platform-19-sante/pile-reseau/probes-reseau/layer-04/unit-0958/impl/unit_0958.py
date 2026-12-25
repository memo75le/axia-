from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0958Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0958Result:
    if not key:
        raise ValueError("E_UNIT_0958_INVALID")
    if not value:
        raise ValueError("E_UNIT_0958_INVALID")
    return Unit0958Result(key=key, value=value)
