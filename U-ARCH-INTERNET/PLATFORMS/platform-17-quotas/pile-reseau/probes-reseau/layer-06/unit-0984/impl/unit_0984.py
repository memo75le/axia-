from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0984Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0984Result:
    if not key:
        raise ValueError("E_UNIT_0984_INVALID")
    if not value:
        raise ValueError("E_UNIT_0984_INVALID")
    return Unit0984Result(key=key, value=value)
