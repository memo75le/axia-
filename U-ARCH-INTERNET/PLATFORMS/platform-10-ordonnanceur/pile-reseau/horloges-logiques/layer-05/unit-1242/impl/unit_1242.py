from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1242Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1242Result:
    if not key:
        raise ValueError("E_UNIT_1242_INVALID")
    if not value:
        raise ValueError("E_UNIT_1242_INVALID")
    return Unit1242Result(key=key, value=value)
