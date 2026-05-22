

Core tech stack
We use dm.dll version 3.1233 (32-bit), so we need to use 32-bit python version as well
I downloaded and installed python 3.11 (32-bit/x86)

Create environment for this project
```
& "C:\Users\<user>\AppData\Local\Programs\Python\Python311-32\python.exe" -m venv dm_env_32
```

Activate the environment
```
dm_env_32\Scripts\Activate.ps1
```

Install other packages
```
pip install pywin32 comtypes PyQt5 pillow opencv-python mss
pip install "PyQt-Fluent-Widgets[full]" -i https://pypi.org/simple/
pip install qtawesome
```


