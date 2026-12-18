from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0057Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0057Result:
    if not key:
        raise ValueError("E_UNIT_0057_INVALID")
    if not value:
        raise ValueError("E_UNIT_0057_INVALID")
    return Unit0057Result(key=key, value=value)
