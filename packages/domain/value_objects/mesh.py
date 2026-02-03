"""Mesh settings value object"""
from dataclasses import dataclass


@dataclass(frozen=True)
class MeshSettings:
    """
    Настройки сетки (immutable)
    
    Attributes:
        cell_size: Размер ячейки [m]
        max_cells: Максимальное количество ячеек
    """
    cell_size: float
    max_cells: int
    
    def __post_init__(self):
        if self.cell_size <= 0:
            raise ValueError(f"Cell size must be > 0, got {self.cell_size}")
        if self.max_cells <= 0:
            raise ValueError(f"Max cells must be > 0, got {self.max_cells}")
    
    def estimate_cell_count(self, domain_volume: float) -> int:
        """Оценка количества ячеек для заданного объёма"""
        cell_volume = self.cell_size ** 3
        return int(domain_volume / cell_volume)
