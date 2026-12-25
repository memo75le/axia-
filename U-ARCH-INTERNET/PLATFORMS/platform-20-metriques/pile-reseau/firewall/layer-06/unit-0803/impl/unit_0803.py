from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0803Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0803Result:
    if not key:
        raise ValueError("E_UNIT_0803_INVALID")
    if not value:
        raise ValueError("E_UNIT_0803_INVALID")
    return Unit0803Result(key=key, value=value)
