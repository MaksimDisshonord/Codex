import datetime
import subprocess
from pycaw.pycaw import AudioUtilities



def time(result):
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(current_time)

def notepad(result):
    subprocess.Popen(["notepad.exe"])

def browser(result):
    subprocess.Popen([
        r"C:\Program Files\Mozilla Firefox\firefox.exe"
    ])

def steam(result):
    subprocess.Popen([
        r"D:\Client\steam.exe"
    ])

def telegram(result):
    subprocess.Popen([
        r"D:\Games\Telegram Desktop\Telegram.exe"
    ])

def discord(result):
    subprocess.Popen([
        r"C:\Users\User\AppData\Local\Discord\Discord.exe"
    ])

def volume_mute(result):
    device = AudioUtilities.GetSpeakers()
    volume = device.EndpointVolume

    if "выключи звук" in result:
        volume.SetMute(1, None)  # Mute
    elif "включи звук" in result:
        volume.SetMute(0, None)  # Unmute


actions = {
    'time': time,
    'notepad': notepad,
    'browser': browser,
    'steam': steam,
    'telegram': telegram,
    'discord': discord,
    'volume_mute': volume_mute
}



