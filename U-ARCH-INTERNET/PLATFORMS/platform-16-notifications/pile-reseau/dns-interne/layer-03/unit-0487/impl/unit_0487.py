from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0487Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0487Result:
    if not key:
        raise ValueError("E_UNIT_0487_INVALID")
    if not value:
        raise ValueError("E_UNIT_0487_INVALID")
    return Unit0487Result(key=key, value=value)
