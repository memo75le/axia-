from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0697Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0697Result:
    if not key:
        raise ValueError("E_UNIT_0697_INVALID")
    if not value:
        raise ValueError("E_UNIT_0697_INVALID")
    return Unit0697Result(key=key, value=value)
