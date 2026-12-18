from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0294Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0294Result:
    if not key:
        raise ValueError("E_UNIT_0294_INVALID")
    if not value:
        raise ValueError("E_UNIT_0294_INVALID")
    return Unit0294Result(key=key, value=value)
