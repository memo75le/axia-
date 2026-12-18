from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0557Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0557Result:
    if not key:
        raise ValueError("E_UNIT_0557_INVALID")
    if not value:
        raise ValueError("E_UNIT_0557_INVALID")
    return Unit0557Result(key=key, value=value)
