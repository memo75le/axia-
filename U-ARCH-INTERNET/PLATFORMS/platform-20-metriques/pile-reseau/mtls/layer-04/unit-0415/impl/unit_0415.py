from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0415Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0415Result:
    if not key:
        raise ValueError("E_UNIT_0415_INVALID")
    if not value:
        raise ValueError("E_UNIT_0415_INVALID")
    return Unit0415Result(key=key, value=value)
