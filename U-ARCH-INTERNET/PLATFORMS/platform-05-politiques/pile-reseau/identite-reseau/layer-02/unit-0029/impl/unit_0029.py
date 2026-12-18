from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0029Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0029Result:
    if not key:
        raise ValueError("E_UNIT_0029_INVALID")
    if not value:
        raise ValueError("E_UNIT_0029_INVALID")
    return Unit0029Result(key=key, value=value)
