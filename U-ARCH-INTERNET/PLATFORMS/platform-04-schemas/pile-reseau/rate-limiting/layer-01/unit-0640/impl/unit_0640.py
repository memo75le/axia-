from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0640Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0640Result:
    if not key:
        raise ValueError("E_UNIT_0640_INVALID")
    if not value:
        raise ValueError("E_UNIT_0640_INVALID")
    return Unit0640Result(key=key, value=value)
