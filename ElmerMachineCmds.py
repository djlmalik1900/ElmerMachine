# -*- coding: utf-8 -*-
"""Commands of the Elmer Machine workbench.

Every command runs one of the macros of the 'macros' folder exactly as
FreeCAD would run it from Macro > Macros (same code, same behaviour). The
macros are NOT modified: you can still edit them, or run them alone.
The file is read at every click, so a change in a macro is used at once.
"""

import os
import traceback

import FreeCAD as App
import FreeCADGui as Gui

ROOT = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(ROOT, "Resources", "icons")
MACROS = os.path.join(ROOT, "macros")

# (command id, macro file, icon, menu text, tooltip)
GEOMETRY = [
    ("ElmerMachine_Geometry2D", "MachineGeometry2D.FCMacro", "MachineGeometry2D",
     "Machine geometry 2D",
     "Open a 2D machine template and edit stator, rotor and slot parameters"),
    ("ElmerMachine_Geometry3D", "MachineGeometry3D.FCMacro", "MachineGeometry3D",
     "Machine geometry 3D",
     "Open a 3D machine template (slots, skew, cage) and edit its parameters"),
    ("ElmerMachine_Winding", "WindingDesigner.FCMacro", "WindingDesigner",
     "Winding designer (3D)",
     "Generate the 3D stator winding (single or double layer)"),
    ("ElmerMachine_SketchToFaces", "SketchToFaces.FCMacro", "SketchToFaces",
     "Sketch to faces",
     "Convert the selected sketch into all the enclosed faces"),
    ("ElmerMachine_Symmetry2D", "Symmetry2D.FCMacro", "Symmetry2D",
     "Extract one pole (2D)",
     "Cut one pole of the selected 2D geometry"),
    ("ElmerMachine_Symmetry3D", "Symmetry3D.FCMacro", "Symmetry3D",
     "Extract one pole / half (3D)",
     "Cut one pole and / or the XY symmetry half of the selected 3D bodies"),
]

SETUP = [
    ("ElmerMachine_Entities", "ElmerEntities.FCMacro", "ElmerEntities",
     "Entities", "Bodies and boundaries (2D and 3D) used by all the other tools"),
    ("ElmerMachine_Materials", "ElmerMaterials.FCMacro", "ElmerMaterials",
     "Materials", "Materials, BH curves and core losses"),
    ("ElmerMachine_Magnets", "ElmerMagnets.FCMacro", "ElmerMagnets",
     "Magnets", "Magnetization direction of the permanent magnets"),
    ("ElmerMachine_Excitation", "ElmerExcitation.FCMacro", "ElmerExcitation",
     "Excitation", "Currents, windings and circuits"),
    ("ElmerMachine_Boundary", "ElmerBoundary.FCMacro", "ElmerBoundary",
     "Boundary conditions", "Dirichlet, periodic, mortar and sliding boundaries"),
    ("ElmerMachine_Motion", "ElmerMotion.FCMacro", "ElmerMotion",
     "Motion", "Rotation / translation, Arkkio torque, kinematics solver"),
    ("ElmerMachine_Solver", "ElmerSolver.FCMacro", "ElmerSolver",
     "Solver settings", "Equations, solvers, time stepping and outputs"),
]

SOLVE = [
    ("ElmerMachine_Mesh", "ElmerMeshGenerator.FCMacro", "ElmerMeshGenerator",
     "Mesh generator", "Gmsh + ElmerGrid mesh, local sizes per entity"),
    ("ElmerMachine_WriteRun", "ElmerWriteRun.FCMacro", "ElmerWriteRun",
     "Write case and run", "Write case.sif and run ElmerSolver (threads or MPI)"),
    ("ElmerMachine_Parametric", "ElmerParametric.FCMacro", "ElmerParametric",
     "Parametric study", "Run many cases with other values (current, angle, "
     "circuit R/L/C, materials ...), numbered results, table and plot"),
    ("ElmerMachine_Plot", "ElmerPlot.FCMacro", "ElmerPlot",
     "Plot results", "Analyze and plot circuit_output.dat"),
]

TOOLBARS = [
    ("Elmer Geometry", GEOMETRY),
    ("Elmer Setup", SETUP),
    ("Elmer Solve", SOLVE),
]

# messages of the macros that need no second pop-up
QUIET = ("Cancelled.", "Nothing selected.")


def _qt5_alias_on():
    """FreeCAD 1.0 (Qt 5, PySide2): the macros import PySide6, so make
    'PySide6' an alias of the PySide2 of FreeCAD while such a macro loads.
    Returns the module names added (to remove them afterwards: matplotlib
    must not see a fake PySide6). Does nothing with real PySide6."""

    import sys
    import types

    try:
        import PySide6.QtWidgets  # noqa: F401
        return []
    except ImportError:
        pass

    try:
        from PySide2 import QtCore, QtGui, QtWidgets
    except ImportError:
        return []

    # Qt 6 moved these classes from QtWidgets to QtGui
    for name in ("QAction", "QActionGroup", "QShortcut"):
        if not hasattr(QtGui, name) and hasattr(QtWidgets, name):
            setattr(QtGui, name, getattr(QtWidgets, name))

    # Qt 6 names: exec() instead of exec_()
    for cls in ("QDialog", "QMenu", "QApplication", "QMessageBox"):
        c = getattr(QtWidgets, cls, None)
        if c is not None and not hasattr(c, "exec") and hasattr(c, "exec_"):
            try:
                setattr(c, "exec", c.exec_)
            except Exception:
                pass

    pkg = types.ModuleType("PySide6")
    pkg.__path__ = []

    added = ["PySide6"]

    for name, mod in (("QtCore", QtCore), ("QtGui", QtGui),
                      ("QtWidgets", QtWidgets)):
        setattr(pkg, name, mod)
        sys.modules["PySide6." + name] = mod
        added.append("PySide6." + name)

    sys.modules["PySide6"] = pkg

    return added


def _qt5_alias_off(added):

    import sys

    for name in added:
        sys.modules.pop(name, None)


def run_macro(filename):
    """Run a macro file the way FreeCAD does (as __main__)."""

    path = os.path.join(MACROS, filename)

    if not os.path.isfile(path):
        raise RuntimeError("Macro not found: " + path)

    with open(path, "r", encoding="utf-8") as f:
        code = f.read()

    namespace = {"__name__": "__main__", "__file__": path}

    # only the macros that import PySide6 need the alias
    added = _qt5_alias_on() if "PySide6" in code else []

    try:
        exec(compile(code, path, "exec"), namespace)
    finally:
        _qt5_alias_off(added)


class MacroCommand:

    def __init__(self, macro, icon, text, tip):
        self.macro = macro
        self.icon = icon
        self.text = text
        self.tip = tip

    def GetResources(self):
        return {
            "Pixmap": os.path.join(ICONS, self.icon + ".svg"),
            "MenuText": self.text,
            "ToolTip": self.tip,
        }

    def IsActive(self):
        return True

    def Activated(self):

        try:
            run_macro(self.macro)

        except Exception as e:

            App.Console.PrintError(
                "Elmer Machine - %s: %s\n" % (self.text, e)
            )

            if str(e) in QUIET:
                return

            App.Console.PrintError(traceback.format_exc() + "\n")

            try:
                from PySide6 import QtWidgets
                QtWidgets.QMessageBox.warning(
                    Gui.getMainWindow(), self.text,
                    "%s\n\nDetails are in the Report view." % e
                )
            except Exception:
                pass


def register():
    """Register all commands; returns {toolbar name: [command ids]}."""

    bars = {}

    for bar, items in TOOLBARS:

        ids = []

        for cid, macro, icon, text, tip in items:
            Gui.addCommand(cid, MacroCommand(macro, icon, text, tip))
            ids.append(cid)

        bars[bar] = ids

    return bars
