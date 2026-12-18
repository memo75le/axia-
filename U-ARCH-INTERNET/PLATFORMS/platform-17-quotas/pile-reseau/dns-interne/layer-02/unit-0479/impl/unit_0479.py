from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0479Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0479Result:
    if not key:
        raise ValueError("E_UNIT_0479_INVALID")
    if not value:
        raise ValueError("E_UNIT_0479_INVALID")
    return Unit0479Result(key=key, value=value)
