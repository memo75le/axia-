from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0771Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0771Result:
    if not key:
        raise ValueError("E_UNIT_0771_INVALID")
    if not value:
        raise ValueError("E_UNIT_0771_INVALID")
    return Unit0771Result(key=key, value=value)
