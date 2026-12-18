from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0049Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0049Result:
    if not key:
        raise ValueError("E_UNIT_0049_INVALID")
    if not value:
        raise ValueError("E_UNIT_0049_INVALID")
    return Unit0049Result(key=key, value=value)
