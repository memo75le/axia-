from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0776Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0776Result:
    if not key:
        raise ValueError("E_UNIT_0776_INVALID")
    if not value:
        raise ValueError("E_UNIT_0776_INVALID")
    return Unit0776Result(key=key, value=value)
