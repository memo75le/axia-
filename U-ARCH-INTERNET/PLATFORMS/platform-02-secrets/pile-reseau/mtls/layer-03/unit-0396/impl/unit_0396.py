from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0396Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0396Result:
    if not key:
        raise ValueError("E_UNIT_0396_INVALID")
    if not value:
        raise ValueError("E_UNIT_0396_INVALID")
    return Unit0396Result(key=key, value=value)
