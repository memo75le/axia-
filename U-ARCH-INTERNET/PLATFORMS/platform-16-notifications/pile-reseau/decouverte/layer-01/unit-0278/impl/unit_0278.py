from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0278Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0278Result:
    if not key:
        raise ValueError("E_UNIT_0278_INVALID")
    if not value:
        raise ValueError("E_UNIT_0278_INVALID")
    return Unit0278Result(key=key, value=value)
