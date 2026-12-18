from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0031Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0031Result:
    if not key:
        raise ValueError("E_UNIT_0031_INVALID")
    if not value:
        raise ValueError("E_UNIT_0031_INVALID")
    return Unit0031Result(key=key, value=value)
