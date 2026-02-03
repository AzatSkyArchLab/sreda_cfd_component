"""Port (interface) for CFD solver"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional
from dataclasses import dataclass

from packages.domain.entities.domain import Domain
from packages.domain.value_objects.wind import WindConditions
from packages.domain.value_objects.mesh import MeshSettings


@dataclass
class SimulationResult:
    """Результат CFD симуляции"""
    case_dir: Path
    success: bool
    iterations: int
    residuals: dict[str, float]
    execution_time: float  # seconds
    velocity_field: Optional[Path] = None  # Path to U field
    pressure_field: Optional[Path] = None  # Path to p field


class CFDSolverPort(ABC):
    """
    Port (интерфейс) для CFD солвера
    
    Реализации:
    - OpenFOAMAdapter (infrastructure layer)
    - MockSolver (для unit тестов)
    """
    
    @abstractmethod
    def create_case(
        self,
        domain: Domain,
        wind: WindConditions,
        mesh: MeshSettings,
        case_dir: Path,
    ) -> Path:
        """
        Создать OpenFOAM case
        
        Returns:
            Path to created case directory
        """
        pass
    
    @abstractmethod
    def run_simulation(
        self,
        case_dir: Path,
        max_iterations: int = 1000,
    ) -> SimulationResult:
        """
        Запустить CFD расчёт
        
        Returns:
            SimulationResult with execution details
        """
        pass
    
    @abstractmethod
    def parse_results(self, case_dir: Path) -> dict:
        """
        Парсинг результатов расчёта
        
        Returns:
            Dict with velocity, pressure fields, etc.
        """
        pass
