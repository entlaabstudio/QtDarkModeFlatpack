# AutoDark – dark palette + QSS at startup (Flatpak)
import os, FreeCAD, FreeCADGui

def _apply_theme():
    try:
        try:
            from PySide6 import QtWidgets, QtGui, QtCore
        except Exception:
            from PySide2 import QtWidgets, QtGui, QtCore

        app = QtWidgets.QApplication.instance()
        if not app:
            FreeCAD.Console.PrintError("AutoDark: no QApplication instance\n")
            return

        app.setStyle("Fusion")

        pal = QtGui.QPalette()
        pal.setColor(QtGui.QPalette.Window, QtGui.QColor(43,43,43))
        pal.setColor(QtGui.QPalette.Base, QtGui.QColor(32,32,32))
        pal.setColor(QtGui.QPalette.AlternateBase, QtGui.QColor(50,50,50))
        pal.setColor(QtGui.QPalette.Text, QtCore.Qt.white)
        pal.setColor(QtGui.QPalette.WindowText, QtCore.Qt.white)
        pal.setColor(QtGui.QPalette.Button, QtGui.QColor(60,60,60))
        pal.setColor(QtGui.QPalette.ButtonText, QtCore.Qt.white)
        pal.setColor(QtGui.QPalette.ToolTipBase, QtCore.Qt.white)
        pal.setColor(QtGui.QPalette.ToolTipText, QtCore.Qt.black)
        pal.setColor(QtGui.QPalette.Highlight, QtGui.QColor(90,120,200))
        pal.setColor(QtGui.QPalette.HighlightedText, QtCore.Qt.white)
        app.setPalette(pal)

        qss_path = os.path.expanduser(
            "~/.var/app/org.freecad.FreeCAD/data/FreeCAD/Styles/dark_freecad.qss"
        )
        if os.path.isfile(qss_path):
            with open(qss_path, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())

        FreeCAD.Console.PrintMessage("AutoDark: theme applied\n")

    except Exception as e:
        FreeCAD.Console.PrintError(f"AutoDark error: {e}\n")

class AutoDarkWorkbench(FreeCADGui.Workbench):
    MenuText = "AutoDark"
    ToolTip = "Apply dark theme (palette + QSS) at startup"
    def Initialize(self): pass
    def Activated(self): pass
    def GetClassName(self): return "Gui::PythonWorkbench"

FreeCADGui.addWorkbench(AutoDarkWorkbench())
_apply_theme()
