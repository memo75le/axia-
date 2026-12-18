from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0440Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0440Result:
    if not key:
        raise ValueError("E_UNIT_0440_INVALID")
    if not value:
        raise ValueError("E_UNIT_0440_INVALID")
    return Unit0440Result(key=key, value=value)
