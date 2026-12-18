from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1166Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1166Result:
    if not key:
        raise ValueError("E_UNIT_1166_INVALID")
    if not value:
        raise ValueError("E_UNIT_1166_INVALID")
    return Unit1166Result(key=key, value=value)
