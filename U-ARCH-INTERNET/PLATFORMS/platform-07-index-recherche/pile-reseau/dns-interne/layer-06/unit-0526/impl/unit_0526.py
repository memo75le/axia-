from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0526Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0526Result:
    if not key:
        raise ValueError("E_UNIT_0526_INVALID")
    if not value:
        raise ValueError("E_UNIT_0526_INVALID")
    return Unit0526Result(key=key, value=value)
