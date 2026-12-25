from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0748Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0748Result:
    if not key:
        raise ValueError("E_UNIT_0748_INVALID")
    if not value:
        raise ValueError("E_UNIT_0748_INVALID")
    return Unit0748Result(key=key, value=value)
