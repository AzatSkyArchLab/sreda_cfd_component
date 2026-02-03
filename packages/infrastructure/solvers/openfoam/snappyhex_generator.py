"""snappyHexMesh configuration generator"""
from pathlib import Path
from typing import List


def create_snappyhex_dict(
    stl_files: List[str],
    cell_size: float,
    refinement_levels: dict,
    case_dir: Path
):
    """Создать snappyHexMeshDict"""
    
    # Geometry entries
    geometry_entries = ""
    for stl_file in stl_files:
        name = Path(stl_file).stem
        geometry_entries += f"""    {name}
    {{
        type triSurfaceMesh;
        file "{stl_file}";
    }}
"""
    
    # Refinement surfaces entries
    refinement_surfaces_entries = ""
    for stl_file, levels in refinement_levels.items():
        name = Path(stl_file).stem
        refinement_surfaces_entries += f"""        {name}
        {{
            level ({levels['min']} {levels['max']});
            patchInfo
            {{
                type wall;
            }}
        }}
"""
    
    content = f"""/*--------------------------------*- C++ -*----------------------------------*\\
FoamFile
{{
    format      ascii;
    class       dictionary;
    object      snappyHexMeshDict;
}}
// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //

castellatedMesh true;
snap            true;
addLayers       false;

geometry
{{
{geometry_entries}}}

castellatedMeshControls
{{
    maxLocalCells 10000000;
    maxGlobalCells 20000000;
    minRefinementCells 0;
    maxLoadUnbalance 0.10;
    nCellsBetweenLevels 3;
    
    features
    (
    );
    
    refinementSurfaces
    {{
{refinement_surfaces_entries}    }}
    
    refinementRegions
    {{
    }}
    
    resolveFeatureAngle 30;
    
    locationInMesh (1 1 1);
    
    allowFreeStandingZoneFaces true;
}}

snapControls
{{
    nSmoothPatch 3;
    tolerance 2.0;
    nSolveIter 100;
    nRelaxIter 5;
    
    nFeatureSnapIter 10;
    implicitFeatureSnap false;
    explicitFeatureSnap true;
    multiRegionFeatureSnap false;
}}

addLayersControls
{{
    relativeSizes true;
    layers
    {{
    }}
    
    expansionRatio 1.0;
    finalLayerThickness 0.3;
    minThickness 0.1;
    nGrow 0;
    
    featureAngle 30;
    nRelaxIter 3;
    nSmoothSurfaceNormals 1;
    nSmoothNormals 3;
    nSmoothThickness 10;
    maxFaceThicknessRatio 0.5;
    maxThicknessToMedialRatio 0.3;
    minMedianAxisAngle 90;
    nBufferCellsNoExtrude 0;
    nLayerIter 50;
}}

meshQualityControls
{{
    maxNonOrtho 65;
    maxBoundarySkewness 20;
    maxInternalSkewness 4;
    maxConcave 80;
    minVol 1e-13;
    minTetQuality -1e30;
    minArea -1;
    minTwist 0.02;
    minDeterminant 0.001;
    minFaceWeight 0.05;
    minVolRatio 0.01;
    minTriangleTwist -1;
    
    nSmoothScale 4;
    errorReduction 0.75;
}}

mergeTolerance 1e-6;

// ************************************************************************* //
"""
    
    Path(case_dir / "system" / "snappyHexMeshDict").write_text(content)
