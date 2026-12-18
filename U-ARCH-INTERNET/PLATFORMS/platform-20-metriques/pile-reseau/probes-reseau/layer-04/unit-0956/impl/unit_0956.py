from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0956Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0956Result:
    if not key:
        raise ValueError("E_UNIT_0956_INVALID")
    if not value:
        raise ValueError("E_UNIT_0956_INVALID")
    return Unit0956Result(key=key, value=value)
