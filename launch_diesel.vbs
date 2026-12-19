Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")

scriptDir = FSO.GetParentFolderName(WScript.ScriptFullName)
pythonExe = scriptDir & "\venv\Scripts\pythonw.exe"
mainScript = scriptDir & "\main.py"

WshShell.CurrentDirectory = scriptDir
WshShell.Run Chr(34) & pythonExe & Chr(34) & " " & Chr(34) & mainScript & Chr(34), 0, False