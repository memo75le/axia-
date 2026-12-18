from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0419Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0419Result:
    if not key:
        raise ValueError("E_UNIT_0419_INVALID")
    if not value:
        raise ValueError("E_UNIT_0419_INVALID")
    return Unit0419Result(key=key, value=value)
