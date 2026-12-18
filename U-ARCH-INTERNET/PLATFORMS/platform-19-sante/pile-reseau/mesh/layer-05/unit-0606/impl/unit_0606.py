from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0606Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0606Result:
    if not key:
        raise ValueError("E_UNIT_0606_INVALID")
    if not value:
        raise ValueError("E_UNIT_0606_INVALID")
    return Unit0606Result(key=key, value=value)
