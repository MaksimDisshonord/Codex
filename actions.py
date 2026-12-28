import datetime
import subprocess

def time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(current_time)

def notepad():
    subprocess.Popen(["notepad.exe"])

def browser():
    subprocess.Popen([
        r"C:\Program Files\Mozilla Firefox\firefox.exe"
    ])

def steam():
    subprocess.Popen([
        r"D:\Client\steam.exe"
    ])

actions = {
    'time': time,
    'notepad': notepad,
    'browser': browser,
    'steam': steam
}



