"""
Validation Test #2: Simple Building
====================================
Кубическое здание 10x10x10m в потоке.
"""
import pytest
from pathlib import Path

from packages.domain.entities.domain import Domain
from packages.domain.value_objects.wind import WindConditions
from packages.domain.value_objects.mesh import MeshSettings
from packages.infrastructure.solvers.openfoam.adapter import OpenFOAMAdapter
from packages.infrastructure.solvers.openfoam.building_mesh_generator import (
    Building, 
    create_building_block_mesh
)


@pytest.mark.validation
@pytest.mark.slow
def test_simple_building_flow():
    """
    Test Case: 10x10x10m cubic building
    
    Setup:
    - Domain: 150m x 100m x 60m
    - Building: 10x10x10m at center (x=70-80, y=45-55, z=0-10)
    - Wind: 5 m/s from West
    """
    # Arrange
    domain = Domain(
        length=150.0,
        width=100.0,
        height=60.0
    )
    
    wind = WindConditions(
        velocity=5.0,
        direction=270.0,  # West
        reference_height=10.0
    )
    
    mesh = MeshSettings(
        cell_size=5.0,
        max_cells=500000
    )
    
    # Building: 10x10x10m cube at center
    building = Building(
        x_min=70.0,
        x_max=80.0,
        y_min=45.0,
        y_max=55.0,
        z_min=0.0,
        z_max=10.0
    )
    
    case_dir = Path("/opt/cfd-platform/cases/validation/simple_building_test")
    
    # Act
    solver = OpenFOAMAdapter()
    
    # Create case structure
    case_dir.mkdir(parents=True, exist_ok=True)
    (case_dir / "0").mkdir(exist_ok=True)
    (case_dir / "constant").mkdir(exist_ok=True)
    (case_dir / "system").mkdir(exist_ok=True)
    
    # Use building mesh generator instead of standard blockMesh
    create_building_block_mesh(
        domain_bounds=domain.bounds,
        building=building,
        cell_size=mesh.cell_size,
        case_dir=case_dir
    )
    
    # Create other files
    solver._create_boundary_conditions(wind, case_dir)
    solver._create_control_dict(case_dir)
    solver._create_fv_schemes(case_dir)
    solver._create_fv_solution(case_dir)
    solver._create_physical_properties(case_dir)
    solver._create_momentum_transport(case_dir)
    
    # Run simulation
    result = solver.run_simulation(case_dir, max_iterations=1000)
    
    # Assert
    assert result.success, "Simulation should complete successfully"
    assert result.execution_time > 0
    assert (case_dir / "1000" / "U").exists()
    
    print(f"\n✅ Simple building test passed!")
    print(f"   Building: 10x10x10m cube")
    print(f"   Execution time: {result.execution_time:.2f}s")
    print(f"   Case directory: {case_dir}")
    
    # TODO: Validate wake zone, separation, etc.
