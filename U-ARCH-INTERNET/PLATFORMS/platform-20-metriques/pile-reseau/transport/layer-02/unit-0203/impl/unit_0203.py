from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0203Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0203Result:
    if not key:
        raise ValueError("E_UNIT_0203_INVALID")
    if not value:
        raise ValueError("E_UNIT_0203_INVALID")
    return Unit0203Result(key=key, value=value)
