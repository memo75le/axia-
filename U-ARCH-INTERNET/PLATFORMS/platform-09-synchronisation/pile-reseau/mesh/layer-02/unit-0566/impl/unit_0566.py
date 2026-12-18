from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0566Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0566Result:
    if not key:
        raise ValueError("E_UNIT_0566_INVALID")
    if not value:
        raise ValueError("E_UNIT_0566_INVALID")
    return Unit0566Result(key=key, value=value)
