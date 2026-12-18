from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0494Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0494Result:
    if not key:
        raise ValueError("E_UNIT_0494_INVALID")
    if not value:
        raise ValueError("E_UNIT_0494_INVALID")
    return Unit0494Result(key=key, value=value)
