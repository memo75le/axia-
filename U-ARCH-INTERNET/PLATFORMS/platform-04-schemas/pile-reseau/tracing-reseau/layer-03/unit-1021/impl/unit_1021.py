from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1021Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1021Result:
    if not key:
        raise ValueError("E_UNIT_1021_INVALID")
    if not value:
        raise ValueError("E_UNIT_1021_INVALID")
    return Unit1021Result(key=key, value=value)
