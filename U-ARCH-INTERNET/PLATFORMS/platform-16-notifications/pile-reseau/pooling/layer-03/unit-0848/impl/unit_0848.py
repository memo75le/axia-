from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0848Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0848Result:
    if not key:
        raise ValueError("E_UNIT_0848_INVALID")
    if not value:
        raise ValueError("E_UNIT_0848_INVALID")
    return Unit0848Result(key=key, value=value)
