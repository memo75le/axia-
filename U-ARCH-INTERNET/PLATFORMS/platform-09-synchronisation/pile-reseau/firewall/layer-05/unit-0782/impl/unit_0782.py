from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0782Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0782Result:
    if not key:
        raise ValueError("E_UNIT_0782_INVALID")
    if not value:
        raise ValueError("E_UNIT_0782_INVALID")
    return Unit0782Result(key=key, value=value)
