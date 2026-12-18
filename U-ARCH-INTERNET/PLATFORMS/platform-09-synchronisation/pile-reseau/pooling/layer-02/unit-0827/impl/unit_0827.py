from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0827Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0827Result:
    if not key:
        raise ValueError("E_UNIT_0827_INVALID")
    if not value:
        raise ValueError("E_UNIT_0827_INVALID")
    return Unit0827Result(key=key, value=value)
