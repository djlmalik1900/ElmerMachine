# Elmer Machine (FreeCAD workbench)

Tools to build electrical-machine models for **Elmer FEM** in FreeCAD:
geometry, entities, materials, magnets, excitation, boundary conditions,
motion, solver settings, mesh (Gmsh + ElmerGrid), `case.sif` writer/runner
(OpenMP threads or MPI) and circuit plots.

Three toolbars (and the menu *Elmer Machine*), in the order of the work:

| Toolbar | Tools |
|---|---|
| Elmer Geometry | Machine geometry 2D, Machine geometry 3D, Winding designer, Sketch to faces, Extract one pole 2D / 3D |
| Elmer Setup | Entities, Materials, Magnets, Excitation, Boundary conditions, Motion, Solver settings |
| Elmer Solve | Mesh generator, Write case and run, Plot results |

The tools are the original macros, unchanged, in the folder `macros/`
(each can still be run alone from *Macro > Macros*).

## Install

* **Addon Manager** (after the repository is public): *Tools > Addon manager*,
  or add the repository URL under *Addon manager options > Custom repositories*
  (branch `main`).
* **By hand**: copy the folder `ElmerMachine` into the `Mod` folder of FreeCAD
  (*Linux* `~/.local/share/FreeCAD/Mod`, check with `App.getUserAppDataDir()`)
  and restart FreeCAD. Select the workbench **Elmer Machine**.

## Requirements

FreeCAD 1.0 or newer (FreeCAD 1.0 uses Qt 5: the workbench maps `PySide6` to PySide2 automatically), and installed on your computer:
Gmsh, ElmerGrid, ElmerSolver (for MPI runs: Elmer built with `-DWITH_MPI=ON`
and OpenMPI). The plot tool uses matplotlib and numpy (included in FreeCAD).

## Notes

* Settings are saved in the FreeCAD document (entities, materials, ...) and in
  the user parameters, as before.
* Keep the image files of the templates (`stator_<template>.png`,
  `rotor_<template>.png`, `S_Slots/`, `R_Slots/`) next to your templates; they
  are not part of this repository.
