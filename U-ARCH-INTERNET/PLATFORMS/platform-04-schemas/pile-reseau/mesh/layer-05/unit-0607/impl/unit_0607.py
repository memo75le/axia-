from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0607Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0607Result:
    if not key:
        raise ValueError("E_UNIT_0607_INVALID")
    if not value:
        raise ValueError("E_UNIT_0607_INVALID")
    return Unit0607Result(key=key, value=value)
