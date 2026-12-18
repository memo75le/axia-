from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0236Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0236Result:
    if not key:
        raise ValueError("E_UNIT_0236_INVALID")
    if not value:
        raise ValueError("E_UNIT_0236_INVALID")
    return Unit0236Result(key=key, value=value)
