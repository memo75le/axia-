from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0706Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0706Result:
    if not key:
        raise ValueError("E_UNIT_0706_INVALID")
    if not value:
        raise ValueError("E_UNIT_0706_INVALID")
    return Unit0706Result(key=key, value=value)
