from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0746Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0746Result:
    if not key:
        raise ValueError("E_UNIT_0746_INVALID")
    if not value:
        raise ValueError("E_UNIT_0746_INVALID")
    return Unit0746Result(key=key, value=value)
