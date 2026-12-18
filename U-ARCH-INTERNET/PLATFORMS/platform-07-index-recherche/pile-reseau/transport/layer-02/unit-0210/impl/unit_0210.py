from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0210Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0210Result:
    if not key:
        raise ValueError("E_UNIT_0210_INVALID")
    if not value:
        raise ValueError("E_UNIT_0210_INVALID")
    return Unit0210Result(key=key, value=value)
