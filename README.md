# Elmer FEM Workbench for FreeCAD

This workbench is designed to facilitate the modeling and preparation of electromagnetic simulations of electrical machines using the Finite Element Method (FEM) with the help of **AI**.

Integrating **FreeCAD, Gmsh, and Elmer FEM**, it provides a collection of tools and macros to simplify the simulation workflow, from geometry design to mesh generation and solver configuration.

The workbench includes geometry templates for rotating electrical machines, allowing users to create and customize machine geometries by defining their main dimensions and parameters. It also provides tools for preparing simulation models, including material assignment, magnet definition, winding configuration, excitation settings, boundary conditions, and motion setup.

By automating repetitive modeling and simulation preparation tasks, the workbench aims to make electromagnetic analysis of electrical machines more accessible, efficient, and organized.

## Main Features

- **Geometry Design:** Parametric 2D and 3D geometry creation tools.
- **Machine Templates:** Configurable geometry templates for rotating electrical machines.
- **Geometry Preparation:** Tools for building and organizing simulation faces and regions.
- **Mesh Generation:** Integration with Gmsh for finite element mesh generation.
- **Material Definition:** Assignment and configuration of electromagnetic materials.
- **Magnet Configuration:** Definition of permanent magnet properties and magnetization.
- **Winding Configuration:** Setup of machine windings and coil arrangements.
- **Excitation Setup:** Configuration of electrical excitations.
- **Boundary Conditions:** Definition of electromagnetic boundary conditions and symmetry.
- **Motion Setup:** Preparation of rotating machine motion and associated interfaces.
- **Solver Configuration:** Preparation of Elmer FEM solver settings.
- **Post-processing:** Tools for running simulations and visualizing results.

The objective is to provide an integrated environment for preparing electrical machine models and performing electromagnetic FEM simulations within the FreeCAD ecosystem.

## Screenshots

### Workbench Interface
![Workbench](Screenshots/Workbench.png)

### Electrical Machine Geometry
![Machine Geometry](Screenshots/MachineTemplate.png)
![3D Machine Geometry](Screenshots/Geometry3D.png)

### Mesh with Gmsh and ElmerGrid
![Geometry Mesh](Screenshots/MeshGenerator.png)
### Electromagnetic Simulation
![Simulation](Screenshots/Simulation.png)

Demonstration

Watch the following video to see the Elmer FEM Workbench in action:

▶️ Watch the demonstration on YouTube  https://youtu.be/0sy9tSIZ_30 
## 🎬 Demonstration Video

Click the image below to watch the demonstration of Elmer FEM Workbench for FreeCAD.

[![Elmer FEM Workbench Demonstration](https://img.youtube.com/vi/0sy9tSIZ_30 /maxresdefault.jpg)](https://www.youtube.com/watch?v=0sy9tSIZ_30 )
The video demonstrates an example workflow, from electrical machine geometry creation to mesh generation, simulation setup, and result visualization.

## Install

* **Addon Manager** (after the repository is public): *Tools > Addon manager*,
  or add the repository URL under *Addon manager options > Custom repositories*
  (branch `main`).
* **By hand**: copy the folder `ElmerMachine` into the `Mod` folder of FreeCAD
  (*Win* "c/programm/FreeCAD/Mod", *Linux* `~/.local/share/FreeCAD/Mod`, check with `App.getUserAppDataDir()`)
  and restart FreeCAD. Select the workbench **Elmer Machine**.

## Requirements

FreeCAD 1.0 or newer (FreeCAD 1.0 uses Qt 5: the workbench maps `PySide6` to PySide2 automatically), and installed on your computer:
Gmsh, ElmerGrid, ElmerSolver (for MPI runs: Elmer built with `-DWITH_MPI=ON`
and OpenMPI). The plot tool uses matplotlib and numpy (included in FreeCAD).

## Supported Platforms

- Linux
- Windows

Tested with FreeCAD 1.1.4 and newer.

## License

This project is licensed under the GNU General Public License v3.0 or later (GPL-3.0-or-later).

See the [LICENSE](LICENSE) file for details.

## Disclaimer

This software is provided "as is", without warranty of any kind.
Users are responsible for validating their simulation models,
results, and engineering calculations.

## Contact

For questions, bug reports, suggestions, or contributions related to this project, feel free to get in touch.

- **GitHub Issues:** For reporting bugs, requesting features, or discussing technical problems.
- **Contributions:** Contributions, improvements, and suggestions are welcome.

**Author:** A. Djebli 
**GitHub:** https://github.com/djlmalik1900
