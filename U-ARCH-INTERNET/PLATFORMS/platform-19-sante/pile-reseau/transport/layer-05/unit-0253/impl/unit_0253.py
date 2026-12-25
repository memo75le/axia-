from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0253Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0253Result:
    if not key:
        raise ValueError("E_UNIT_0253_INVALID")
    if not value:
        raise ValueError("E_UNIT_0253_INVALID")
    return Unit0253Result(key=key, value=value)
