from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0972Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0972Result:
    if not key:
        raise ValueError("E_UNIT_0972_INVALID")
    if not value:
        raise ValueError("E_UNIT_0972_INVALID")
    return Unit0972Result(key=key, value=value)
