from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0804Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0804Result:
    if not key:
        raise ValueError("E_UNIT_0804_INVALID")
    if not value:
        raise ValueError("E_UNIT_0804_INVALID")
    return Unit0804Result(key=key, value=value)
