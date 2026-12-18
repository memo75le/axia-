from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0149Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0149Result:
    if not key:
        raise ValueError("E_UNIT_0149_INVALID")
    if not value:
        raise ValueError("E_UNIT_0149_INVALID")
    return Unit0149Result(key=key, value=value)
