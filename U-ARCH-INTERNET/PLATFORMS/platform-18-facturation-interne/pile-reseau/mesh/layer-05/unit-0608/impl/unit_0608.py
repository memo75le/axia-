from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0608Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0608Result:
    if not key:
        raise ValueError("E_UNIT_0608_INVALID")
    if not value:
        raise ValueError("E_UNIT_0608_INVALID")
    return Unit0608Result(key=key, value=value)
