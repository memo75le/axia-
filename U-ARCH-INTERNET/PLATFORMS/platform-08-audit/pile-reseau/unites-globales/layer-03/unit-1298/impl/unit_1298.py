from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1298Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1298Result:
    if not key:
        raise ValueError("E_UNIT_1298_INVALID")
    if not value:
        raise ValueError("E_UNIT_1298_INVALID")
    return Unit1298Result(key=key, value=value)
