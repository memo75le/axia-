from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1294Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1294Result:
    if not key:
        raise ValueError("E_UNIT_1294_INVALID")
    if not value:
        raise ValueError("E_UNIT_1294_INVALID")
    return Unit1294Result(key=key, value=value)
