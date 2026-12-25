from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0969Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0969Result:
    if not key:
        raise ValueError("E_UNIT_0969_INVALID")
    if not value:
        raise ValueError("E_UNIT_0969_INVALID")
    return Unit0969Result(key=key, value=value)
