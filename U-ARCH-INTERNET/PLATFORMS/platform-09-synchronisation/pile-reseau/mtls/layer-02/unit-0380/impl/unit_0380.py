from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0380Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0380Result:
    if not key:
        raise ValueError("E_UNIT_0380_INVALID")
    if not value:
        raise ValueError("E_UNIT_0380_INVALID")
    return Unit0380Result(key=key, value=value)
