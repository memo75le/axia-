from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0628Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0628Result:
    if not key:
        raise ValueError("E_UNIT_0628_INVALID")
    if not value:
        raise ValueError("E_UNIT_0628_INVALID")
    return Unit0628Result(key=key, value=value)
