from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0572Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0572Result:
    if not key:
        raise ValueError("E_UNIT_0572_INVALID")
    if not value:
        raise ValueError("E_UNIT_0572_INVALID")
    return Unit0572Result(key=key, value=value)
