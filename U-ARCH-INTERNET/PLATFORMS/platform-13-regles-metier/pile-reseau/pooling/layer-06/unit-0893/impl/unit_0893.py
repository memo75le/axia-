from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0893Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0893Result:
    if not key:
        raise ValueError("E_UNIT_0893_INVALID")
    if not value:
        raise ValueError("E_UNIT_0893_INVALID")
    return Unit0893Result(key=key, value=value)
