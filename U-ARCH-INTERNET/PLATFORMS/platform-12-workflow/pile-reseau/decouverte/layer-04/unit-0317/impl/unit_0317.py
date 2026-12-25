from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0317Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0317Result:
    if not key:
        raise ValueError("E_UNIT_0317_INVALID")
    if not value:
        raise ValueError("E_UNIT_0317_INVALID")
    return Unit0317Result(key=key, value=value)
