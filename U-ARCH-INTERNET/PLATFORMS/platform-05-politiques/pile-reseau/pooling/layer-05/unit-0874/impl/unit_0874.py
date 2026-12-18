from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0874Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0874Result:
    if not key:
        raise ValueError("E_UNIT_0874_INVALID")
    if not value:
        raise ValueError("E_UNIT_0874_INVALID")
    return Unit0874Result(key=key, value=value)
