from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1286Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1286Result:
    if not key:
        raise ValueError("E_UNIT_1286_INVALID")
    if not value:
        raise ValueError("E_UNIT_1286_INVALID")
    return Unit1286Result(key=key, value=value)
