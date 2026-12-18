from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0281Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0281Result:
    if not key:
        raise ValueError("E_UNIT_0281_INVALID")
    if not value:
        raise ValueError("E_UNIT_0281_INVALID")
    return Unit0281Result(key=key, value=value)
