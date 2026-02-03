"""Domain entity - расчётный домен для CFD"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Domain:
    """
    Расчётный домен для CFD симуляции
    
    Attributes:
        length: Длина по X [m]
        width: Ширина по Y [m]
        height: Высота по Z [m]
    """
    length: float
    width: float
    height: float
    
    def __post_init__(self):
        """Валидация после инициализации"""
        if self.length <= 0:
            raise ValueError(f"Domain length must be > 0, got {self.length}")
        if self.width <= 0:
            raise ValueError(f"Domain width must be > 0, got {self.width}")
        if self.height <= 0:
            raise ValueError(f"Domain height must be > 0, got {self.height}")
    
    @property
    def volume(self) -> float:
        """Объём домена [m³]"""
        return self.length * self.width * self.height
    
    @property
    def bounds(self) -> dict:
        """Границы домена в формате OpenFOAM"""
        return {
            "xMin": 0.0,
            "xMax": self.length,
            "yMin": 0.0,
            "yMax": self.width,
            "zMin": 0.0,
            "zMax": self.height,
        }
