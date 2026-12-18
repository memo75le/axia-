from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0995Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0995Result:
    if not key:
        raise ValueError("E_UNIT_0995_INVALID")
    if not value:
        raise ValueError("E_UNIT_0995_INVALID")
    return Unit0995Result(key=key, value=value)
