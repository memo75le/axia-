from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0869Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0869Result:
    if not key:
        raise ValueError("E_UNIT_0869_INVALID")
    if not value:
        raise ValueError("E_UNIT_0869_INVALID")
    return Unit0869Result(key=key, value=value)
