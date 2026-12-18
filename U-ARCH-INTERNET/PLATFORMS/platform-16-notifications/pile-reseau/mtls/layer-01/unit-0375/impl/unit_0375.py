from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0375Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0375Result:
    if not key:
        raise ValueError("E_UNIT_0375_INVALID")
    if not value:
        raise ValueError("E_UNIT_0375_INVALID")
    return Unit0375Result(key=key, value=value)
