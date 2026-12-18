from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1229Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1229Result:
    if not key:
        raise ValueError("E_UNIT_1229_INVALID")
    if not value:
        raise ValueError("E_UNIT_1229_INVALID")
    return Unit1229Result(key=key, value=value)
