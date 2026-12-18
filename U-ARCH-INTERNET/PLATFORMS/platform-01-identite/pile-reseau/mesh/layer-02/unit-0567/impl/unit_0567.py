from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0567Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0567Result:
    if not key:
        raise ValueError("E_UNIT_0567_INVALID")
    if not value:
        raise ValueError("E_UNIT_0567_INVALID")
    return Unit0567Result(key=key, value=value)
