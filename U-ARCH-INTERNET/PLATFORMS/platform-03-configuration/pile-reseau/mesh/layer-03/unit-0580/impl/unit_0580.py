from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0580Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0580Result:
    if not key:
        raise ValueError("E_UNIT_0580_INVALID")
    if not value:
        raise ValueError("E_UNIT_0580_INVALID")
    return Unit0580Result(key=key, value=value)
