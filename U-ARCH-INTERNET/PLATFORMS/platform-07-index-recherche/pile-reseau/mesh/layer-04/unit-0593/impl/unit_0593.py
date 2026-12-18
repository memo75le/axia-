from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0593Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0593Result:
    if not key:
        raise ValueError("E_UNIT_0593_INVALID")
    if not value:
        raise ValueError("E_UNIT_0593_INVALID")
    return Unit0593Result(key=key, value=value)
