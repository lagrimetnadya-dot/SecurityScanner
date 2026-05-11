import tkinter as tk
import psutil
import socket
import subprocess

# -------------------
# FIREWALL
# -------------------

def check_firewall():
    try:
        data = subprocess.check_output(
            "netsh advfirewall show allprofiles",
            shell=True
        ).decode()

        return "ACTIVE" if "ON" in data else "DISABLED"
    except:
        return "UNKNOWN"


# -------------------
# ANTIVIRUS DETECTION (only detection, not antivirus)
# -------------------

def detect_antivirus():
    av_keywords = ["defender", "avast", "avg", "kaspersky", "bitdefender", "avira", "mcafee", "norton"]
    found = []

    for proc in psutil.process_iter(['name']):
        try:
            name = proc.info['name'].lower()

            for av in av_keywords:
                if av in name:
                    found.append(av.upper())
        except:
            pass

    if found:
        return ", ".join(set(found))
    return "NOT DETECTED"


# -------------------
# PASSWORD CHECK
# -------------------

def check_password(pwd):
    score = 0

    if len(pwd) >= 8:
        score += 1
    if any(c.isupper() for c in pwd):
        score += 1
    if any(c.isdigit() for c in pwd):
        score += 1
    if any(c in "!@#$%^&*" for c in pwd):
        score += 1

    if score <= 1:
        return "WEAK"
    elif score == 2:
        return "MEDIUM"
    return "STRONG"


# -------------------
# PORT SCAN
# -------------------

def scan_ports():
    ports = [21,22,23,80,443,445,3389]
    open_ports = []

    for p in ports:
        s = socket.socket()
        s.settimeout(0.3)

        if s.connect_ex(("127.0.0.1", p)) == 0:
            open_ports.append(p)

        s.close()

    return open_ports


# -------------------
# SYSTEM INFO
# -------------------

def cpu_ram():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return cpu, ram


# -------------------
# SCAN BUTTON
# -------------------

def run_scan():
    output.delete(1.0, tk.END)

    firewall = check_firewall()
    antivirus = detect_antivirus()
    ports = scan_ports()
    cpu, ram = cpu_ram()

    output.insert(tk.END, "🔍 SYSTEM SECURITY SCAN\n")
    output.insert(tk.END, "-------------------------\n\n")

    output.insert(tk.END, f"🛡️ Firewall: {firewall}\n")
    output.insert(tk.END, f"🦠 Antivirus Detected: {antivirus}\n")
    output.insert(tk.END, f"🌐 Open Ports: {ports}\n")
    output.insert(tk.END, f"⚙️ CPU Usage: {cpu}%\n")
    output.insert(tk.END, f"💾 RAM Usage: {ram}%\n")


# -------------------
# PASSWORD BUTTON
# -------------------

def check_pwd():
    pwd = password_entry.get()
    strength = check_password(pwd)

    output.insert(tk.END, f"\n🔐 Password Strength: {strength}\n")


# -------------------
# UI
# -------------------

root = tk.Tk()
root.title("Security Scanner")
root.geometry("750x550")
root.configure(bg="black")

title = tk.Label(
    root,
    text="SECURITY SCANNER",
    fg="lime",
    bg="black",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

tk.Button(
    root,
    text="SCAN SYSTEM",
    command=run_scan,
    bg="green",
    fg="white",
    font=("Arial", 14)
).pack(pady=10)

password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)

tk.Button(
    root,
    text="CHECK PASSWORD",
    command=check_pwd
).pack(pady=5)

output = tk.Text(
    root,
    bg="black",
    fg="lime",
    font=("Consolas", 11)
)
output.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()