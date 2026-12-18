from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0856Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0856Result:
    if not key:
        raise ValueError("E_UNIT_0856_INVALID")
    if not value:
        raise ValueError("E_UNIT_0856_INVALID")
    return Unit0856Result(key=key, value=value)
