from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0046Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0046Result:
    if not key:
        raise ValueError("E_UNIT_0046_INVALID")
    if not value:
        raise ValueError("E_UNIT_0046_INVALID")
    return Unit0046Result(key=key, value=value)
