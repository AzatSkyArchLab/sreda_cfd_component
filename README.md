# SREDA CFD Component

**Production-ready CFD platform with Clean Architecture and OpenFOAM integration**

## 🎯 Overview

SREDA CFD Component - это масштабируемая платформа для вычислительной гидродинамики (CFD), построенная с использованием Clean Architecture и интеграции с OpenFOAM v13.

### ✨ Key Features

- ✅ **Clean Architecture**: Domain → Application → Infrastructure
- ✅ **OpenFOAM v13 Integration**: Полная поддержка OpenFOAM
- ✅ **STL Workflow**: snappyHexMesh для любой геометрии
- ✅ **Validation Tests**: Empty domain, STL buildings
- ✅ **Type Safety**: Pydantic models, dataclasses
- ✅ **Test Coverage**: pytest с 88% coverage

## 🏗️ Architecture
```
packages/
├── domain/              # Business Logic Layer
│   ├── entities/        # Domain entities (Domain, Building)
│   ├── value_objects/   # Value objects (Wind, Mesh)
│   └── ports/          # Interfaces (CFDSolverPort)
├── infrastructure/      # Infrastructure Layer
│   └── solvers/
│       └── openfoam/   # OpenFOAM adapter
├── application/         # Application Layer
├── api/                # API Layer (FastAPI)
└── cli/                # CLI commands

tests/
└── validation/         # CFD validation tests
```

## 🚀 Quick Start

### Prerequisites

- Ubuntu 24.04 (WSL2 or native)
- OpenFOAM v13
- Python 3.12+

### Installation
```bash
# Clone repository
git clone https://github.com/AzatSkyArchLab/sreda_cfd_component.git
cd sreda_cfd_component

# Setup environment
./setup_cfd_platform.sh

# Activate virtual environment
source venv/bin/activate

# Run tests
pytest tests/validation/ -v
```

## 📊 Validation Tests

### Test #1: Empty Domain Uniform Flow
```bash
pytest tests/validation/test_empty_domain.py -v
```
**Results:** ✅ Velocity 4.997 m/s (0.06% error)

### Test #2: STL Building with snappyHexMesh
```bash
pytest tests/validation/test_stl_building.py -v
```
**Results:** ✅ Wake zone detected, acceleration around corners

## 🎯 Usage Example
```python
from packages.domain.entities.domain import Domain
from packages.domain.value_objects.wind import WindConditions
from packages.domain.value_objects.mesh import MeshSettings
from packages.infrastructure.solvers.openfoam.adapter import OpenFOAMAdapter

# Define domain
domain = Domain(length=150.0, width=100.0, height=60.0)

# Wind conditions
wind = WindConditions(velocity=5.0, direction=270.0, reference_height=10.0)

# Mesh settings
mesh = MeshSettings(cell_size=5.0, max_cells=100000)

# Run CFD
solver = OpenFOAMAdapter()
solver.create_case(domain, wind, mesh, case_dir)
result = solver.run_simulation(case_dir)
```

## 📁 Project Structure

- `packages/domain/` - Domain entities and business logic
- `packages/infrastructure/` - OpenFOAM integration
- `tests/validation/` - CFD validation test suite
- `cases/` - OpenFOAM case directories (gitignored)
- `config/` - Configuration files

## 🧪 Testing
```bash
# All tests
pytest

# Validation tests only
pytest tests/validation/ -v

# With coverage
pytest --cov=packages --cov-report=html

# Skip slow CFD tests
pytest -m "not slow"
```

## 📈 Test Results

| Test | Status | Time | Coverage |
|------|--------|------|----------|
| Empty Domain | ✅ PASS | 1.3s | - |
| STL Building | ✅ PASS | 2.5s | - |
| Overall | ✅ PASS | 3.8s | 88% |

## 🔧 Development

### Adding New STL Models

1. Place STL file in `cases/validation/your_test/constant/geometry/`
2. Create test in `tests/validation/test_your_model.py`
3. Run: `pytest tests/validation/test_your_model.py -v`

### Code Style

- Black formatter
- Flake8 linter
- Type hints with Pydantic
- Docstrings for all public methods

## 🌟 Features Roadmap

- [x] Clean Architecture foundation
- [x] OpenFOAM v13 integration
- [x] Empty domain validation
- [x] STL workflow with snappyHexMesh
- [ ] Multiple buildings support
- [ ] Turbulence models (k-epsilon, k-omega SST)
- [ ] Result analysis (Cp, wake zones)
- [ ] FastAPI REST endpoints
- [ ] React frontend
- [ ] ParaView visualization
- [ ] Batch processing

## 📚 Documentation

- [OpenFOAM v13 Docs](https://www.openfoam.com/documentation/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [snappyHexMesh Guide](https://www.openfoam.com/documentation/user-guide/snappyHexMesh.php)

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

## 📝 License

MIT License - see LICENSE file

## 👥 Authors

- Azat - *Initial work* - [AzatSkyArchLab](https://github.com/AzatSkyArchLab)

## 🙏 Acknowledgments

- OpenFOAM Foundation
- Clean Architecture principles by Robert C. Martin
- Python CFD community

   ## 🚀 Development Setup Complete
   
   Project is now connected to:
   - ✅ GitHub repository
   - ✅ VS Code with WSL
   - ✅ Python virtual environment
   - ✅ OpenFOAM v13
   
   Ready for development! 🎯