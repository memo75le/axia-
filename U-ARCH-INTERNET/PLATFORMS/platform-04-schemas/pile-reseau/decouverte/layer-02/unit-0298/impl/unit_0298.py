from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0298Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0298Result:
    if not key:
        raise ValueError("E_UNIT_0298_INVALID")
    if not value:
        raise ValueError("E_UNIT_0298_INVALID")
    return Unit0298Result(key=key, value=value)
