from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0142Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0142Result:
    if not key:
        raise ValueError("E_UNIT_0142_INVALID")
    if not value:
        raise ValueError("E_UNIT_0142_INVALID")
    return Unit0142Result(key=key, value=value)
