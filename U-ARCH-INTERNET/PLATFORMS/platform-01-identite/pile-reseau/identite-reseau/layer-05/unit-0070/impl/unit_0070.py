from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0070Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0070Result:
    if not key:
        raise ValueError("E_UNIT_0070_INVALID")
    if not value:
        raise ValueError("E_UNIT_0070_INVALID")
    return Unit0070Result(key=key, value=value)
