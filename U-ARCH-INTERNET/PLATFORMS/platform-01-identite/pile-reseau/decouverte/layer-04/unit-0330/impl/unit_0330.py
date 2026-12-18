from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0330Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0330Result:
    if not key:
        raise ValueError("E_UNIT_0330_INVALID")
    if not value:
        raise ValueError("E_UNIT_0330_INVALID")
    return Unit0330Result(key=key, value=value)
