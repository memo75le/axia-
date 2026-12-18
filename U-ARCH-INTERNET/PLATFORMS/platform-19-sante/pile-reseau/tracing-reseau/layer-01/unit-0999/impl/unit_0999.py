from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0999Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0999Result:
    if not key:
        raise ValueError("E_UNIT_0999_INVALID")
    if not value:
        raise ValueError("E_UNIT_0999_INVALID")
    return Unit0999Result(key=key, value=value)
