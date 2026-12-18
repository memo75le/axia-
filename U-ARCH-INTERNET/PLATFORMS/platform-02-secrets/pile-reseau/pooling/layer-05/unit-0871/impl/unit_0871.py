from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0871Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0871Result:
    if not key:
        raise ValueError("E_UNIT_0871_INVALID")
    if not value:
        raise ValueError("E_UNIT_0871_INVALID")
    return Unit0871Result(key=key, value=value)
