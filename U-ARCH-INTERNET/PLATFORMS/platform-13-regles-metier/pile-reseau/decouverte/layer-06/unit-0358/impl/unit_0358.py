from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0358Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0358Result:
    if not key:
        raise ValueError("E_UNIT_0358_INVALID")
    if not value:
        raise ValueError("E_UNIT_0358_INVALID")
    return Unit0358Result(key=key, value=value)
