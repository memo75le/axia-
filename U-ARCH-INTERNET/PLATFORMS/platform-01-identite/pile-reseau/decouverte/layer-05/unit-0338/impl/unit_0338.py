from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0338Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0338Result:
    if not key:
        raise ValueError("E_UNIT_0338_INVALID")
    if not value:
        raise ValueError("E_UNIT_0338_INVALID")
    return Unit0338Result(key=key, value=value)
