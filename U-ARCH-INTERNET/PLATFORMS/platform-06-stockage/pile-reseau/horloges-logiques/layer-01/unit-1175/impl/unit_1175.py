from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1175Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1175Result:
    if not key:
        raise ValueError("E_UNIT_1175_INVALID")
    if not value:
        raise ValueError("E_UNIT_1175_INVALID")
    return Unit1175Result(key=key, value=value)
