from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0843Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0843Result:
    if not key:
        raise ValueError("E_UNIT_0843_INVALID")
    if not value:
        raise ValueError("E_UNIT_0843_INVALID")
    return Unit0843Result(key=key, value=value)
