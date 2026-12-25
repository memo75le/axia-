from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0961Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0961Result:
    if not key:
        raise ValueError("E_UNIT_0961_INVALID")
    if not value:
        raise ValueError("E_UNIT_0961_INVALID")
    return Unit0961Result(key=key, value=value)
