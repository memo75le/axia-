from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0072Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0072Result:
    if not key:
        raise ValueError("E_UNIT_0072_INVALID")
    if not value:
        raise ValueError("E_UNIT_0072_INVALID")
    return Unit0072Result(key=key, value=value)
