from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0390Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0390Result:
    if not key:
        raise ValueError("E_UNIT_0390_INVALID")
    if not value:
        raise ValueError("E_UNIT_0390_INVALID")
    return Unit0390Result(key=key, value=value)
