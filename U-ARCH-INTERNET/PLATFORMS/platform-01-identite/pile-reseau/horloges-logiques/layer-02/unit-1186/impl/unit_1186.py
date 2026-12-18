from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1186Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1186Result:
    if not key:
        raise ValueError("E_UNIT_1186_INVALID")
    if not value:
        raise ValueError("E_UNIT_1186_INVALID")
    return Unit1186Result(key=key, value=value)
