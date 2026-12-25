from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0951Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0951Result:
    if not key:
        raise ValueError("E_UNIT_0951_INVALID")
    if not value:
        raise ValueError("E_UNIT_0951_INVALID")
    return Unit0951Result(key=key, value=value)
