from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0067Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0067Result:
    if not key:
        raise ValueError("E_UNIT_0067_INVALID")
    if not value:
        raise ValueError("E_UNIT_0067_INVALID")
    return Unit0067Result(key=key, value=value)
