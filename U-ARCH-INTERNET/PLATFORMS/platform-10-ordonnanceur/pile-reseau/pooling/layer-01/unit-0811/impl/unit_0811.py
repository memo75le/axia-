from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0811Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0811Result:
    if not key:
        raise ValueError("E_UNIT_0811_INVALID")
    if not value:
        raise ValueError("E_UNIT_0811_INVALID")
    return Unit0811Result(key=key, value=value)
