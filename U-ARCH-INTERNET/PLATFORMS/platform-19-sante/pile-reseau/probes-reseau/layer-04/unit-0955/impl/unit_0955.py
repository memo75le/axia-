from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0955Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0955Result:
    if not key:
        raise ValueError("E_UNIT_0955_INVALID")
    if not value:
        raise ValueError("E_UNIT_0955_INVALID")
    return Unit0955Result(key=key, value=value)
