from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0096Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0096Result:
    if not key:
        raise ValueError("E_UNIT_0096_INVALID")
    if not value:
        raise ValueError("E_UNIT_0096_INVALID")
    return Unit0096Result(key=key, value=value)
