from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0945Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0945Result:
    if not key:
        raise ValueError("E_UNIT_0945_INVALID")
    if not value:
        raise ValueError("E_UNIT_0945_INVALID")
    return Unit0945Result(key=key, value=value)
