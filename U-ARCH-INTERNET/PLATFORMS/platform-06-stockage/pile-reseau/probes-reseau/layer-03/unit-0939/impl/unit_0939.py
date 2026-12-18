from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0939Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0939Result:
    if not key:
        raise ValueError("E_UNIT_0939_INVALID")
    if not value:
        raise ValueError("E_UNIT_0939_INVALID")
    return Unit0939Result(key=key, value=value)
