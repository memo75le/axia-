from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0651Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0651Result:
    if not key:
        raise ValueError("E_UNIT_0651_INVALID")
    if not value:
        raise ValueError("E_UNIT_0651_INVALID")
    return Unit0651Result(key=key, value=value)
