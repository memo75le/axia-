from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0231Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0231Result:
    if not key:
        raise ValueError("E_UNIT_0231_INVALID")
    if not value:
        raise ValueError("E_UNIT_0231_INVALID")
    return Unit0231Result(key=key, value=value)
