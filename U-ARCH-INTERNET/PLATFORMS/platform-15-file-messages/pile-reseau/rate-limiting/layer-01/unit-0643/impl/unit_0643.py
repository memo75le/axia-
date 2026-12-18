from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0643Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0643Result:
    if not key:
        raise ValueError("E_UNIT_0643_INVALID")
    if not value:
        raise ValueError("E_UNIT_0643_INVALID")
    return Unit0643Result(key=key, value=value)
