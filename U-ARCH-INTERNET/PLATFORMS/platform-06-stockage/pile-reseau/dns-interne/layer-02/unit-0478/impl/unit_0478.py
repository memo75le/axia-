from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0478Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0478Result:
    if not key:
        raise ValueError("E_UNIT_0478_INVALID")
    if not value:
        raise ValueError("E_UNIT_0478_INVALID")
    return Unit0478Result(key=key, value=value)
