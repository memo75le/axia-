from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0194Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0194Result:
    if not key:
        raise ValueError("E_UNIT_0194_INVALID")
    if not value:
        raise ValueError("E_UNIT_0194_INVALID")
    return Unit0194Result(key=key, value=value)
