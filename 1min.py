#4.python code to open cmd and keep it one min and close it.
import os
import time
os.system("start cmd")
time.sleep(60)
os.system("taskkill /f /im cmd.exe")