import datetime
import subprocess

def time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(current_time)

def notepad():
    subprocess.Popen(["notepad.exe"])

actions = {
    'time': time,
    'notepad': notepad
}



