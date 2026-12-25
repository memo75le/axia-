from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0354Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0354Result:
    if not key:
        raise ValueError("E_UNIT_0354_INVALID")
    if not value:
        raise ValueError("E_UNIT_0354_INVALID")
    return Unit0354Result(key=key, value=value)
