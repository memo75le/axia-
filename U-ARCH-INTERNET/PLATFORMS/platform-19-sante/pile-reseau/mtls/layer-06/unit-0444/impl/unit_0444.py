from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0444Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0444Result:
    if not key:
        raise ValueError("E_UNIT_0444_INVALID")
    if not value:
        raise ValueError("E_UNIT_0444_INVALID")
    return Unit0444Result(key=key, value=value)
