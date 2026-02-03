"""Wind conditions value object"""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class WindConditions:
    """
    Условия ветра (immutable)
    
    Attributes:
        velocity: Скорость ветра [m/s]
        direction: Направление [degrees, 0=North, 90=East, 180=South, 270=West]
        reference_height: Высота измерения [m]
    """
    velocity: float
    direction: float
    reference_height: float
    
    def __post_init__(self):
        if self.velocity <= 0:
            raise ValueError(f"Wind velocity must be > 0, got {self.velocity}")
        if not (0 <= self.direction < 360):
            raise ValueError(f"Wind direction must be [0, 360), got {self.direction}")
        if self.reference_height <= 0:
            raise ValueError(f"Reference height must be > 0, got {self.reference_height}")
    
    @property
    def velocity_components(self) -> tuple[float, float, float]:
        """
        Компоненты скорости ветра (Ux, Uy, Uz)
        
        Convention:
        - 0° (North) = +Y direction
        - 90° (East) = +X direction
        - 180° (South) = -Y direction
        - 270° (West) = -X direction
        """
        rad = math.radians(self.direction)
        ux = self.velocity * math.sin(rad)
        uy = self.velocity * math.cos(rad)
        uz = 0.0
        return (ux, uy, uz)

