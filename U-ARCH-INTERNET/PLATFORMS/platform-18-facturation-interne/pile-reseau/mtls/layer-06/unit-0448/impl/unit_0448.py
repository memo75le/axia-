from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0448Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0448Result:
    if not key:
        raise ValueError("E_UNIT_0448_INVALID")
    if not value:
        raise ValueError("E_UNIT_0448_INVALID")
    return Unit0448Result(key=key, value=value)
