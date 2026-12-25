from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0664Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0664Result:
    if not key:
        raise ValueError("E_UNIT_0664_INVALID")
    if not value:
        raise ValueError("E_UNIT_0664_INVALID")
    return Unit0664Result(key=key, value=value)
