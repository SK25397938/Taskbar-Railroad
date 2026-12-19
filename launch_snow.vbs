Set shell = CreateObject("WScript.Shell")
shell.CurrentDirectory = "C:\Users\user\OneDrive\Documents\Snow"
shell.Run """C:\Users\user\OneDrive\Documents\Snow\venv\Scripts\pythonw.exe"" ""C:\Users\user\OneDrive\Documents\Snow\snow.py""", 0, False
