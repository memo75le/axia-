from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0169Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0169Result:
    if not key:
        raise ValueError("E_UNIT_0169_INVALID")
    if not value:
        raise ValueError("E_UNIT_0169_INVALID")
    return Unit0169Result(key=key, value=value)
