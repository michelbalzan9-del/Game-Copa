import cx_Freeze
executaveis = [ 
               cx_Freeze.Executable(
                   script="main.py", 
                   icon="bases/icone.ico",
                    target_name="WorldCupNeymar.exe"
                   ) ]
cx_Freeze.setup(
    name = "World Cup - Neymar Game",
    options={
        "build_exe":{
            "packages":["pygame", "pyttsx3", "pyttsx3.drivers", "pyttsx3.drivers.espeak", "pyttsx3.drivers.sapi5", "comtypes"],
            "include_files":["bases","recursos", "log.dat"]
        }
    }, executables = executaveis
)