"""
Validation Test #3: STL Building with snappyHexMesh
====================================================
Кубическое здание из STL файла.
"""
import pytest
from pathlib import Path

from packages.domain.entities.domain import Domain
from packages.domain.value_objects.wind import WindConditions
from packages.domain.value_objects.mesh import MeshSettings
from packages.infrastructure.solvers.openfoam.adapter import OpenFOAMAdapter


@pytest.mark.validation
@pytest.mark.slow
def test_stl_building_flow():
    """
    Test Case: 10x10x10m building from STL
    
    Setup:
    - Domain: 150m x 100m x 60m
    - Building: 10x10x10m STL (already created)
    - Wind: 5 m/s from West
    - Mesh: snappyHexMesh with refinement
    
    Expected:
    - Clean mesh around building
    - Wake zone formation
    - Flow separation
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
    
    # Base mesh: 10m cells (snappyHex will refine)
    mesh = MeshSettings(
        cell_size=10.0,
        max_cells=1000000
    )
    
    case_dir = Path("/opt/cfd-platform/cases/validation/stl_building_test")
    
    # STL file (already exists from previous step)
    stl_files = ["building.stl"]
    
    # Act
    solver = OpenFOAMAdapter()
    
    # Create case with STL
    solver.create_case_with_stl(
        domain=domain,
        wind=wind,
        mesh=mesh,
        stl_files=stl_files,
        case_dir=case_dir
    )
    
    # Run with snappyHexMesh
    result = solver.run_snappyhex_simulation(case_dir, max_iterations=1000)
    
    # Assert
    assert result.success, "Simulation should complete successfully"
    assert result.execution_time > 0
    assert (case_dir / "1000" / "U").exists()
    
    print(f"\n✅ STL building test passed!")
    print(f"   STL: building.stl (10x10x10m)")
    print(f"   Mesh: snappyHexMesh with refinement")
    print(f"   Execution time: {result.execution_time:.2f}s")
    print(f"   Case directory: {case_dir}")
    
    # TODO: Analyze flow around building
    # TODO: Extract Cp on building surfaces
    # TODO: Measure wake length
