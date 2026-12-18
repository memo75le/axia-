from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0507Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0507Result:
    if not key:
        raise ValueError("E_UNIT_0507_INVALID")
    if not value:
        raise ValueError("E_UNIT_0507_INVALID")
    return Unit0507Result(key=key, value=value)
