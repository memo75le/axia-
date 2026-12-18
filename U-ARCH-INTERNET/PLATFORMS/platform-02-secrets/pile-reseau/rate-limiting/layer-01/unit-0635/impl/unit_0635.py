from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0635Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0635Result:
    if not key:
        raise ValueError("E_UNIT_0635_INVALID")
    if not value:
        raise ValueError("E_UNIT_0635_INVALID")
    return Unit0635Result(key=key, value=value)
