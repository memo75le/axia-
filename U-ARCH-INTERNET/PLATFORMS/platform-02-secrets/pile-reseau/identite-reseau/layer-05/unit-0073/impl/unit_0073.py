from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0073Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0073Result:
    if not key:
        raise ValueError("E_UNIT_0073_INVALID")
    if not value:
        raise ValueError("E_UNIT_0073_INVALID")
    return Unit0073Result(key=key, value=value)
