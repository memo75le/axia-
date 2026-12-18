from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0100Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0100Result:
    if not key:
        raise ValueError("E_UNIT_0100_INVALID")
    if not value:
        raise ValueError("E_UNIT_0100_INVALID")
    return Unit0100Result(key=key, value=value)
