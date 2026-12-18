from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0279Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0279Result:
    if not key:
        raise ValueError("E_UNIT_0279_INVALID")
    if not value:
        raise ValueError("E_UNIT_0279_INVALID")
    return Unit0279Result(key=key, value=value)
