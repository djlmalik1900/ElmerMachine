# -*- coding: utf-8 -*-
# Elmer Machine workbench - GUI initialisation.
#
# FreeCAD runs this file with exec(), so names imported at the top are not
# visible inside functions: every method imports what it needs itself.


class ElmerMachineWorkbench(Workbench):

    import os as _os
    import ElmerMachineCmds as _cmds

    MenuText = "Elmer Machine"
    ToolTip = "Electrical machine models for Elmer FEM: geometry, setup, mesh, run"
    Icon = _os.path.join(_cmds.ICONS, "ElmerMachine.svg")

    def Initialize(self):

        import ElmerMachineCmds

        bars = ElmerMachineCmds.register()

        for name, ids in bars.items():
            self.appendToolbar(name, ids)

        self.appendMenu(
            "Elmer Machine", [i for ids in bars.values() for i in ids]
        )

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(ElmerMachineWorkbench())
