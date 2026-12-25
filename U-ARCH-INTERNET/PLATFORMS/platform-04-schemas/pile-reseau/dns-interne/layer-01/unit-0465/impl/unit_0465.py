from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0465Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0465Result:
    if not key:
        raise ValueError("E_UNIT_0465_INVALID")
    if not value:
        raise ValueError("E_UNIT_0465_INVALID")
    return Unit0465Result(key=key, value=value)
