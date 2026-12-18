from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0931Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0931Result:
    if not key:
        raise ValueError("E_UNIT_0931_INVALID")
    if not value:
        raise ValueError("E_UNIT_0931_INVALID")
    return Unit0931Result(key=key, value=value)
