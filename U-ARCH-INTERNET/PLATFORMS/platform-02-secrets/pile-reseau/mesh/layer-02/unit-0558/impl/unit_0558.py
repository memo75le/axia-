from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0558Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0558Result:
    if not key:
        raise ValueError("E_UNIT_0558_INVALID")
    if not value:
        raise ValueError("E_UNIT_0558_INVALID")
    return Unit0558Result(key=key, value=value)
