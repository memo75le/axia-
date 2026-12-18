from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0797Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0797Result:
    if not key:
        raise ValueError("E_UNIT_0797_INVALID")
    if not value:
        raise ValueError("E_UNIT_0797_INVALID")
    return Unit0797Result(key=key, value=value)
