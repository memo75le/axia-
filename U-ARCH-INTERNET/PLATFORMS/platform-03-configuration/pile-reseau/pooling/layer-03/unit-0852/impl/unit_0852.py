from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0852Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0852Result:
    if not key:
        raise ValueError("E_UNIT_0852_INVALID")
    if not value:
        raise ValueError("E_UNIT_0852_INVALID")
    return Unit0852Result(key=key, value=value)
