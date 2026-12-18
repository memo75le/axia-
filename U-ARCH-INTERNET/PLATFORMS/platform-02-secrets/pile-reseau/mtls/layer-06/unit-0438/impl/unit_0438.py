from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0438Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0438Result:
    if not key:
        raise ValueError("E_UNIT_0438_INVALID")
    if not value:
        raise ValueError("E_UNIT_0438_INVALID")
    return Unit0438Result(key=key, value=value)
