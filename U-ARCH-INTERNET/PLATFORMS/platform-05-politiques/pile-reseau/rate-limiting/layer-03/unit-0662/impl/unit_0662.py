from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0662Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0662Result:
    if not key:
        raise ValueError("E_UNIT_0662_INVALID")
    if not value:
        raise ValueError("E_UNIT_0662_INVALID")
    return Unit0662Result(key=key, value=value)
