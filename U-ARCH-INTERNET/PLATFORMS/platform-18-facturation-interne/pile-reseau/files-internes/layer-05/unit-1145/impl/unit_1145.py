from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1145Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1145Result:
    if not key:
        raise ValueError("E_UNIT_1145_INVALID")
    if not value:
        raise ValueError("E_UNIT_1145_INVALID")
    return Unit1145Result(key=key, value=value)
