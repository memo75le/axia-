from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0260Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0260Result:
    if not key:
        raise ValueError("E_UNIT_0260_INVALID")
    if not value:
        raise ValueError("E_UNIT_0260_INVALID")
    return Unit0260Result(key=key, value=value)
