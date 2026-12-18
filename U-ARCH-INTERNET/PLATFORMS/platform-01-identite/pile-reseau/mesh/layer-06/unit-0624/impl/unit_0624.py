from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0624Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0624Result:
    if not key:
        raise ValueError("E_UNIT_0624_INVALID")
    if not value:
        raise ValueError("E_UNIT_0624_INVALID")
    return Unit0624Result(key=key, value=value)
