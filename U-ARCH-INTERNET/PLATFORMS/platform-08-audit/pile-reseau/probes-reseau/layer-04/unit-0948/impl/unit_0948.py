from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0948Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0948Result:
    if not key:
        raise ValueError("E_UNIT_0948_INVALID")
    if not value:
        raise ValueError("E_UNIT_0948_INVALID")
    return Unit0948Result(key=key, value=value)
