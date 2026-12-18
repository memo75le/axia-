from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0934Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0934Result:
    if not key:
        raise ValueError("E_UNIT_0934_INVALID")
    if not value:
        raise ValueError("E_UNIT_0934_INVALID")
    return Unit0934Result(key=key, value=value)
