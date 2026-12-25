from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0837Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0837Result:
    if not key:
        raise ValueError("E_UNIT_0837_INVALID")
    if not value:
        raise ValueError("E_UNIT_0837_INVALID")
    return Unit0837Result(key=key, value=value)
