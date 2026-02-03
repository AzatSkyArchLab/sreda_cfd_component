"""Building mesh generator using blockMesh"""
from pathlib import Path
from dataclasses import dataclass


@dataclass
class Building:
    """Простое кубическое здание"""
    x_min: float
    x_max: float
    y_min: float
    y_max: float
    z_min: float
    z_max: float


def create_building_block_mesh(
    domain_bounds: dict,
    building: Building,
    cell_size: float,
    case_dir: Path
):
    """
    Создаёт blockMesh с зданием.
    
    Стратегия: Разбиваем домен на блоки вокруг здания
    """
    
    # Координаты
    x0, x1 = domain_bounds['xMin'], domain_bounds['xMax']
    y0, y1 = domain_bounds['yMin'], domain_bounds['yMax']
    z0, z1 = domain_bounds['zMin'], domain_bounds['zMax']
    
    bx0, bx1 = building.x_min, building.x_max
    by0, by1 = building.y_min, building.y_max
    bz0, bz1 = building.z_min, building.z_max
    
    # Количество ячеек
    def cells(length):
        return max(1, int(length / cell_size))
    
    # Vertices: 27 точек (3x3x3 сетка вокруг здания)
    vertices = f"""vertices
(
    // Layer 0 (ground, z=0)
    ({x0} {y0} {z0})   // 0
    ({bx0} {y0} {z0})  // 1
    ({bx1} {y0} {z0})  // 2
    ({x1} {y0} {z0})   // 3
    
    ({x0} {by0} {z0})  // 4
    ({bx0} {by0} {z0}) // 5
    ({bx1} {by0} {z0}) // 6
    ({x1} {by0} {z0})  // 7
    
    ({x0} {by1} {z0})  // 8
    ({bx0} {by1} {z0}) // 9
    ({bx1} {by1} {z0}) // 10
    ({x1} {by1} {z0})  // 11
    
    ({x0} {y1} {z0})   // 12
    ({bx0} {y1} {z0})  // 13
    ({bx1} {y1} {z0})  // 14
    ({x1} {y1} {z0})   // 15
    
    // Layer 1 (building base, z=bz0)
    ({x0} {y0} {bz0})   // 16
    ({bx0} {y0} {bz0})  // 17
    ({bx1} {y0} {bz0})  // 18
    ({x1} {y0} {bz0})   // 19
    
    ({x0} {by0} {bz0})  // 20
    ({bx0} {by0} {bz0}) // 21
    ({bx1} {by0} {bz0}) // 22
    ({x1} {by0} {bz0})  // 23
    
    ({x0} {by1} {bz0})  // 24
    ({bx0} {by1} {bz0}) // 25
    ({bx1} {by1} {bz0}) // 26
    ({x1} {by1} {bz0})  // 27
    
    ({x0} {y1} {bz0})   // 28
    ({bx0} {y1} {bz0})  // 29
    ({bx1} {y1} {bz0})  // 30
    ({x1} {y1} {bz0})   // 31
    
    // Layer 2 (building top, z=bz1)
    ({x0} {y0} {bz1})   // 32
    ({bx0} {y0} {bz1})  // 33
    ({bx1} {y0} {bz1})  // 34
    ({x1} {y0} {bz1})   // 35
    
    ({x0} {by0} {bz1})  // 36
    ({bx0} {by0} {bz1}) // 37
    ({bx1} {by0} {bz1}) // 38
    ({x1} {by0} {bz1})  // 39
    
    ({x0} {by1} {bz1})  // 40
    ({bx0} {by1} {bz1}) // 41
    ({bx1} {by1} {bz1}) // 42
    ({x1} {by1} {bz1})  // 43
    
    ({x0} {y1} {bz1})   // 44
    ({bx0} {y1} {bz1})  // 45
    ({bx1} {y1} {bz1})  // 46
    ({x1} {y1} {bz1})   // 47
    
    // Layer 3 (domain top, z=z1)
    ({x0} {y0} {z1})   // 48
    ({bx0} {y0} {z1})  // 49
    ({bx1} {y0} {z1})  // 50
    ({x1} {y0} {z1})   // 51
    
    ({x0} {by0} {z1})  // 52
    ({bx0} {by0} {z1}) // 53
    ({bx1} {by0} {z1}) // 54
    ({x1} {by0} {z1})  // 55
    
    ({x0} {by1} {z1})  // 56
    ({bx0} {by1} {z1}) // 57
    ({bx1} {by1} {z1}) // 58
    ({x1} {by1} {z1})  // 59
    
    ({x0} {y1} {z1})   // 60
    ({bx0} {y1} {z1})  // 61
    ({bx1} {y1} {z1})  // 62
    ({x1} {y1} {z1})   // 63
);
"""
    
    # Blocks: все кроме центрального блока здания
    blocks = f"""blocks
(
    // Ground layer blocks (8 blocks around building footprint)
    hex (0 1 5 4 16 17 21 20) ({cells(bx0-x0)} {cells(by0-y0)} {cells(bz0-z0)}) simpleGrading (1 1 1)     // SW
    hex (1 2 6 5 17 18 22 21) ({cells(bx1-bx0)} {cells(by0-y0)} {cells(bz0-z0)}) simpleGrading (1 1 1)    // S
    hex (2 3 7 6 18 19 23 22) ({cells(x1-bx1)} {cells(by0-y0)} {cells(bz0-z0)}) simpleGrading (1 1 1)     // SE
    
    hex (4 5 9 8 20 21 25 24) ({cells(bx0-x0)} {cells(by1-by0)} {cells(bz0-z0)}) simpleGrading (1 1 1)    // W
    // SKIP CENTER (здание)
    hex (6 7 11 10 22 23 27 26) ({cells(x1-bx1)} {cells(by1-by0)} {cells(bz0-z0)}) simpleGrading (1 1 1)  // E
    
    hex (8 9 13 12 24 25 29 28) ({cells(bx0-x0)} {cells(y1-by1)} {cells(bz0-z0)}) simpleGrading (1 1 1)   // NW
    hex (9 10 14 13 25 26 30 29) ({cells(bx1-bx0)} {cells(y1-by1)} {cells(bz0-z0)}) simpleGrading (1 1 1) // N
    hex (10 11 15 14 26 27 31 30) ({cells(x1-bx1)} {cells(y1-by1)} {cells(bz0-z0)}) simpleGrading (1 1 1) // NE
    
    // Building height blocks (8 blocks around building)
    hex (16 17 21 20 32 33 37 36) ({cells(bx0-x0)} {cells(by0-y0)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    hex (17 18 22 21 33 34 38 37) ({cells(bx1-bx0)} {cells(by0-y0)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    hex (18 19 23 22 34 35 39 38) ({cells(x1-bx1)} {cells(by0-y0)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    
    hex (20 21 25 24 36 37 41 40) ({cells(bx0-x0)} {cells(by1-by0)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    // SKIP CENTER (здание)
    hex (22 23 27 26 38 39 43 42) ({cells(x1-bx1)} {cells(by1-by0)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    
    hex (24 25 29 28 40 41 45 44) ({cells(bx0-x0)} {cells(y1-by1)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    hex (25 26 30 29 41 42 46 45) ({cells(bx1-bx0)} {cells(y1-by1)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    hex (26 27 31 30 42 43 47 46) ({cells(x1-bx1)} {cells(y1-by1)} {cells(bz1-bz0)}) simpleGrading (1 1 1)
    
    // Top layer blocks (9 blocks above building)
    hex (32 33 37 36 48 49 53 52) ({cells(bx0-x0)} {cells(by0-y0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (33 34 38 37 49 50 54 53) ({cells(bx1-bx0)} {cells(by0-y0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (34 35 39 38 50 51 55 54) ({cells(x1-bx1)} {cells(by0-y0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    
    hex (36 37 41 40 52 53 57 56) ({cells(bx0-x0)} {cells(by1-by0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (37 38 42 41 53 54 58 57) ({cells(bx1-bx0)} {cells(by1-by0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (38 39 43 42 54 55 59 58) ({cells(x1-bx1)} {cells(by1-by0)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    
    hex (40 41 45 44 56 57 61 60) ({cells(bx0-x0)} {cells(y1-by1)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (41 42 46 45 57 58 62 61) ({cells(bx1-bx0)} {cells(y1-by1)} {cells(z1-bz1)}) simpleGrading (1 1 1)
    hex (42 43 47 46 58 59 63 62) ({cells(x1-bx1)} {cells(y1-by1)} {cells(z1-bz1)}) simpleGrading (1 1 1)
);
"""
    
    # Boundaries: domain + building walls
    boundaries = f"""boundary
(
    inlet
    {{
        type patch;
        faces
        (
            (0 4 20 16)
            (4 8 24 20)
            (8 12 28 24)
            (16 20 36 32)
            (20 24 40 36)
            (24 28 44 40)
            (32 36 52 48)
            (36 40 56 52)
            (40 44 60 56)
        );
    }}
    
    outlet
    {{
        type patch;
        faces
        (
            (3 19 23 7)
            (7 23 27 11)
            (11 27 31 15)
            (19 35 39 23)
            (23 39 43 27)
            (27 43 47 31)
            (35 51 55 39)
            (39 55 59 43)
            (43 59 63 47)
        );
    }}
    
    ground
    {{
        type wall;
        faces
        (
            (0 1 5 4)
            (1 2 6 5)
            (2 3 7 6)
            (4 5 9 8)
            (5 6 10 9)
            (6 7 11 10)
            (8 9 13 12)
            (9 10 14 13)
            (10 11 15 14)
        );
    }}
    
    building
    {{
        type wall;
        faces
        (
            // South face
            (17 18 22 21)
            (21 22 38 37)
            // North face
            (25 26 42 41)
            (29 30 46 45)
            // West face
            (17 21 37 33)
            (21 25 41 37)
            // East face
            (22 26 42 38)
            (26 30 46 42)
            // Top face
            (37 38 42 41)
        );
    }}
    
    top
    {{
        type patch;
        faces
        (
            (48 49 53 52)
            (49 50 54 53)
            (50 51 55 54)
            (52 53 57 56)
            (53 54 58 57)
            (54 55 59 58)
            (56 57 61 60)
            (57 58 62 61)
            (58 59 63 62)
        );
    }}
    
    sides
    {{
        type patch;
        faces
        (
            // South
            (0 1 17 16)
            (1 2 18 17)
            (2 3 19 18)
            (16 17 33 32)
            (17 18 34 33)
            (18 19 35 34)
            (32 33 49 48)
            (33 34 50 49)
            (34 35 51 50)
            // North
            (12 13 29 28)
            (13 14 30 29)
            (14 15 31 30)
            (28 29 45 44)
            (29 30 46 45)
            (30 31 47 46)
            (44 45 61 60)
            (45 46 62 61)
            (46 47 63 62)
        );
    }}
);
"""
    
    content = f"""/*--------------------------------*- C++ -*----------------------------------*\\
FoamFile
{{
    format      ascii;
    class       dictionary;
    object      blockMeshDict;
}}
// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //

convertToMeters 1;

{vertices}

{blocks}

{boundaries}

// ************************************************************************* //
"""
    
    Path(case_dir / "system" / "blockMeshDict").write_text(content)
