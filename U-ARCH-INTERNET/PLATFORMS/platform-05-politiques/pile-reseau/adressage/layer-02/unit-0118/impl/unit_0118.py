from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0118Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0118Result:
    if not key:
        raise ValueError("E_UNIT_0118_INVALID")
    if not value:
        raise ValueError("E_UNIT_0118_INVALID")
    return Unit0118Result(key=key, value=value)
