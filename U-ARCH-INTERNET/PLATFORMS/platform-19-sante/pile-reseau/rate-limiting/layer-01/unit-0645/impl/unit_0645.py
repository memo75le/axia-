from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0645Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0645Result:
    if not key:
        raise ValueError("E_UNIT_0645_INVALID")
    if not value:
        raise ValueError("E_UNIT_0645_INVALID")
    return Unit0645Result(key=key, value=value)
