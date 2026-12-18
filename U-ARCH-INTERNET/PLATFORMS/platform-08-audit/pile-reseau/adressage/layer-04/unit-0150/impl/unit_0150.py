from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0150Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0150Result:
    if not key:
        raise ValueError("E_UNIT_0150_INVALID")
    if not value:
        raise ValueError("E_UNIT_0150_INVALID")
    return Unit0150Result(key=key, value=value)
