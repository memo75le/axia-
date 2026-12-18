from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0081Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0081Result:
    if not key:
        raise ValueError("E_UNIT_0081_INVALID")
    if not value:
        raise ValueError("E_UNIT_0081_INVALID")
    return Unit0081Result(key=key, value=value)
