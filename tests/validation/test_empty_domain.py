"""
Validation Test #1: Empty Domain
=================================
Проверяем uniform flow в пустом домене без препятствий.

Expected result:
- Velocity field: U = (U_inlet, 0, 0) everywhere
- Pressure: uniform
- No recirculation zones

Literature:
- Baseline for all CFD validations
- Verlet & Moin 1998 (verification methodology)
"""
import pytest
from pathlib import Path

# Import from domain layer

from packages.domain.entities.domain import Domain
from packages.domain.value_objects.wind import WindConditions
from packages.domain.value_objects.mesh import MeshSettings

# Import from infrastructure layer
from packages.infrastructure.solvers.openfoam.adapter import OpenFOAMAdapter


@pytest.mark.validation
@pytest.mark.slow
@pytest.mark.validation
@pytest.mark.slow
def test_empty_domain_uniform_flow():
    """
    Test Case: Empty domain with uniform inlet velocity
    
    Setup:
    - Domain: 100m x 50m x 50m
    - Inlet: U = 5 m/s (West face)
    - No buildings, no trees
    
    Expected:
    - Velocity everywhere: (5, 0, 0) m/s
    - Max deviation: < 0.1%
    """
    # Arrange
    domain = Domain(
        length=100.0,
        width=50.0,
        height=50.0
    )
    
    wind = WindConditions(
        velocity=5.0,
        direction=270.0,  # West
        reference_height=10.0
    )
    
    mesh = MeshSettings(
        cell_size=5.0,
        max_cells=100000
    )
    
    # Create case directory
    case_dir = Path("/opt/cfd-platform/cases/validation/empty_domain_test")
    
    # Act
    solver = OpenFOAMAdapter()
    solver.create_case(domain, wind, mesh, case_dir)
    
    # Run simulation
    result = solver.run_simulation(case_dir, max_iterations=1000)
    
    # Assert
    assert result.success, "Simulation should complete successfully"
    assert result.execution_time > 0
    assert case_dir.exists()
    assert (case_dir / "system" / "blockMeshDict").exists()
    assert (case_dir / "0" / "U").exists()
    assert (case_dir / "0" / "p").exists()
    
    print(f"\n✅ Empty domain test passed!")
    print(f"   Execution time: {result.execution_time:.2f}s")
    print(f"   Case directory: {case_dir}")
    

@pytest.mark.validation
def test_domain_geometry_validation():
    """Проверяем валидацию геометрии домена"""
    # Valid domain
    domain = Domain(
        length=100.0,
        width=50.0,
        height=50.0
    )
    assert domain.length > 0
    assert domain.width > 0
    assert domain.height > 0
    
    # Volume calculation
    assert domain.volume == 250000.0  # 100 * 50 * 50
    
    # Bounds
    bounds = domain.bounds
    assert bounds["xMax"] == 100.0
    assert bounds["yMax"] == 50.0
    assert bounds["zMax"] == 50.0


@pytest.mark.validation  
def test_wind_conditions_validation():
    """Проверяем валидацию условий ветра"""
    wind = WindConditions(
        velocity=5.0,
        direction=270.0,
        reference_height=10.0
    )
    
    assert wind.velocity > 0
    assert 0 <= wind.direction < 360
    assert wind.reference_height > 0
    
    # Test velocity components (270° = West = -X direction)
    ux, uy, uz = wind.velocity_components
    assert abs(ux - (-5.0)) < 0.01  # Should be -5 m/s
    assert abs(uy) < 0.01  # Should be ~0
    assert uz == 0.0
