#!/usr/bin/env python3
"""
🔋 Battery Manager Linux – Mode Endurance MAX
Optimisation agressive dès la déconnexion du chargeur.
Dépendances : python3-psutil
Lancement   : sudo python3 battery_manager.py
"""

import os
import time
import subprocess
import psutil

# ─────────────────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────────────────
CHECK_INTERVAL  = 30
SEUIL_CRITIQUE  = 10   # % → actions d'urgence max
SEUIL_FAIBLE    = 20   # % → luminosité encore plus basse

CPU_MAX_BATTERIE = 60  # % CPU max tolérée sur batterie (mode endurance)
CPU_MAX_CRITIQUE = 35  # % CPU max en mode critique

PROCESSUS_PROTEGE = {
    "python3", "python", "bash", "sh", "zsh", "fish",
    "systemd", "Xorg", "Xwayland", "sshd", "login",
    "init", "dbus-daemon", "NetworkManager", "pulseaudio",
    "pipewire", "gdm", "lightdm", "sddm", "gnome-shell",
    "plasmashell", "kwin_x11", "kwin_wayland",
}

# ─────────────────────────────────────────────────────────
SUR_BATTERIE = False  # état global


# ══════════════════════════════════════════════════════════
#  NOTIFICATIONS
# ══════════════════════════════════════════════════════════
def _get_user_env():
    env = os.environ.copy()
    try:
        result = subprocess.run(["who"], capture_output=True, text=True)
        user = result.stdout.split()[0] if result.stdout else None
        if user:
            ps = subprocess.run(
                ["pgrep", "-u", user, "dbus-daemon"],
                capture_output=True, text=True
            )
            pid = ps.stdout.strip().split("\n")[0]
            if pid:
                with open(f"/proc/{pid}/environ", "rb") as f:
                    for item in f.read().split(b"\x00"):
                        if item.startswith(b"DBUS_SESSION_BUS_ADDRESS="):
                            env["DBUS_SESSION_BUS_ADDRESS"] = item.split(b"=", 1)[1].decode()
                        if item.startswith(b"DISPLAY="):
                            env["DISPLAY"] = item.split(b"=", 1)[1].decode()
    except Exception:
        pass
    return env


def notifier(titre: str, message: str, urgence: str = "normal"):
    try:
        subprocess.run(
            ["notify-send", "-u", urgence, titre, message],
            env=_get_user_env(), check=False, capture_output=True
        )
    except FileNotFoundError:
        pass


# ══════════════════════════════════════════════════════════
#  BATTERIE
# ══════════════════════════════════════════════════════════
def lire_batterie():
    batt = psutil.sensors_battery()
    if batt is None:
        return None, None
    return round(batt.percent, 1), batt.power_plugged


# ══════════════════════════════════════════════════════════
#  CPU – GOUVERNEUR & TURBO
# ══════════════════════════════════════════════════════════
def set_gouverneur(gouverneur: str):
    nb_cores = psutil.cpu_count(logical=True)
    for i in range(nb_cores):
        path = f"/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_governor"
        try:
            if os.path.exists(path):
                with open(path, "w") as f:
                    f.write(gouverneur)
        except PermissionError:
            print("  [CPU] Permission refusée → relance avec sudo")
            return
    print(f"  [CPU] Gouverneur → {gouverneur}")


def set_turbo(activer: bool):
    try:
        p_intel = "/sys/devices/system/cpu/intel_pstate/no_turbo"
        p_amd   = "/sys/devices/system/cpu/cpufreq/boost"
        if os.path.exists(p_intel):
            with open(p_intel, "w") as f:
                f.write("1" if not activer else "0")
            print(f"  [TURBO] Intel → {'ON' if activer else 'OFF'}")
        elif os.path.exists(p_amd):
            with open(p_amd, "w") as f:
                f.write("1" if activer else "0")
            print(f"  [TURBO] AMD → {'ON' if activer else 'OFF'}")
    except Exception:
        pass


# ══════════════════════════════════════════════════════════
#  WI-FI POWER SAVE
# ══════════════════════════════════════════════════════════
def set_wifi_powersave(activer: bool):
    try:
        result = subprocess.run(["iw", "dev"], capture_output=True, text=True)
        iface = None
        for line in result.stdout.splitlines():
            if "Interface" in line:
                iface = line.split()[-1]
                break
        if iface:
            mode = "on" if activer else "off"
            subprocess.run(["iw", "dev", iface, "set", "power_save", mode], capture_output=True)
            print(f"  [WIFI] Power save → {mode.upper()} ({iface})")
    except FileNotFoundError:
        pass


# ══════════════════════════════════════════════════════════
#  BLUETOOTH
# ══════════════════════════════════════════════════════════
def set_bluetooth(activer: bool):
    try:
        action = "unblock" if activer else "block"
        subprocess.run(["rfkill", action, "bluetooth"], capture_output=True)
        print(f"  [BT] Bluetooth → {'ON' if activer else 'OFF (bloqué)'}")
    except FileNotFoundError:
        pass


# ══════════════════════════════════════════════════════════
#  DISQUE
# ══════════════════════════════════════════════════════════
def set_disk_powersave(activer: bool):
    try:
        result = subprocess.run(
            ["lsblk", "-dn", "-o", "NAME,TYPE"], capture_output=True, text=True
        )
        for line in result.stdout.splitlines():
            parts = line.split()
            if len(parts) == 2 and parts[1] == "disk":
                dev = f"/dev/{parts[0]}"
                apm = "96" if activer else "254"
                subprocess.run(["hdparm", "-B", apm, dev], capture_output=True)
        if activer:
            print("  [DISK] Mode économie disque activé")
    except FileNotFoundError:
        pass


# ══════════════════════════════════════════════════════════
#  LUMINOSITÉ
# ══════════════════════════════════════════════════════════
def set_luminosite(pourcentage: int):
    try:
        base = "/sys/class/backlight"
        if not os.path.exists(base):
            return
        for bl in os.listdir(base):
            max_path = f"{base}/{bl}/max_brightness"
            cur_path = f"{base}/{bl}/brightness"
            if os.path.exists(max_path) and os.path.exists(cur_path):
                with open(max_path) as f:
                    max_b = int(f.read().strip())
                with open(cur_path, "w") as f:
                    f.write(str(int(max_b * pourcentage / 100)))
                print(f"  [ÉCRAN] Luminosité → {pourcentage}%")
                return
    except Exception:
        pass


# ══════════════════════════════════════════════════════════
#  PROCESSUS GOURMANDS
# ══════════════════════════════════════════════════════════
def tuer_processus_gourmands(seuil_cpu: float):
    tues = []
    for proc in psutil.process_iter(["pid", "name", "cpu_percent", "username"]):
        try:
            cpu = proc.info["cpu_percent"]
            nom = proc.info["name"]
            if cpu is None or cpu < seuil_cpu:
                continue
            if nom in PROCESSUS_PROTEGE:
                continue
            if proc.info["username"] == "root" and os.geteuid() != 0:
                continue
            print(f"  [KILL] {nom} (PID {proc.info['pid']}) → {cpu:.1f}% CPU")
            proc.terminate()
            tues.append(nom)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    if tues:
        notifier("🔋 Processus tué", f"{', '.join(tues)} consommait trop.")
    return tues


# ══════════════════════════════════════════════════════════
#  MODES
# ══════════════════════════════════════════════════════════
def activer_mode_batterie(critique: bool = False):
    """Appelé dès qu'on passe sur batterie. Plus agressif si critique."""
    global SUR_BATTERIE
    label = "CRITIQUE" if critique else "ENDURANCE"
    print(f"\n  ┌─ Mode {label} activé ──────────────────────")
    set_gouverneur("powersave")
    set_turbo(False)
    set_wifi_powersave(True)
    set_bluetooth(False)
    set_disk_powersave(True)
    lum = 25 if critique else 45
    set_luminosite(lum)
    print(f"  └{'─'*44}")
    SUR_BATTERIE = True


def activer_mode_secteur():
    global SUR_BATTERIE
    print("\n  ┌─ Mode SECTEUR (performance) ──────────────")
    set_gouverneur("performance")
    set_turbo(True)
    set_wifi_powersave(False)
    set_bluetooth(True)
    set_luminosite(100)
    print(f"  └{'─'*44}")
    SUR_BATTERIE = False


# ══════════════════════════════════════════════════════════
#  ESTIMATION AUTONOMIE RESTANTE
# ══════════════════════════════════════════════════════════
historique_pct = []

def estimer_autonomie(pct: float) -> str:
    historique_pct.append((time.time(), pct))
    # Garder 10 dernières mesures
    if len(historique_pct) > 10:
        historique_pct.pop(0)
    if len(historique_pct) < 3:
        return "calcul en cours..."
    t0, p0 = historique_pct[0]
    t1, p1 = historique_pct[-1]
    delta_t = t1 - t0  # secondes
    delta_p = p0 - p1  # % consommé
    if delta_p <= 0:
        return "en charge ↑"
    taux = delta_p / delta_t  # % par seconde
    restant = pct / taux       # secondes restantes
    h = int(restant // 3600)
    m = int((restant % 3600) // 60)
    return f"~{h}h{m:02d} restantes"


# ══════════════════════════════════════════════════════════
#  BOUCLE PRINCIPALE
# ══════════════════════════════════════════════════════════
def boucle_principale():
    print("═" * 58)
    print("  🔋 Battery Manager – Mode Endurance MAX")
    print(f"  Optimisation immédiate dès débranchement")
    print(f"  Critique : {SEUIL_CRITIQUE}% | Faible : {SEUIL_FAIBLE}%")
    print("═" * 58)

    for proc in psutil.process_iter(["cpu_percent"]):
        pass
    time.sleep(1)

    while True:
        pct, en_charge = lire_batterie()

        if pct is None:
            print("[INFO] Aucune batterie détectée.")
            time.sleep(60)
            continue

        autonomie = estimer_autonomie(pct) if not en_charge else "branché 🔌"
        icone = "🔌" if en_charge else (
            "🔴" if pct <= SEUIL_CRITIQUE else
            "🟡" if pct <= SEUIL_FAIBLE   else "🟢"
        )
        mode_str = "Secteur ⚡" if en_charge else "Endurance 🌿"
        print(f"[{time.strftime('%H:%M:%S')}] {icone} {pct:5.1f}% | {mode_str} | {autonomie}")

        # ── Logique ────────────────────────────────────────
        if en_charge:
            if SUR_BATTERIE:
                print("  [INFO] Chargeur détecté → mode secteur")
                notifier("🔌 Chargeur branché", "Mode performance rétabli.")
                activer_mode_secteur()

        else:
            # Sur batterie : optimisation immédiate au premier cycle
            if not SUR_BATTERIE:
                notifier("🔋 Sur batterie", f"Mode endurance MAX activé. ({pct}%)")
                activer_mode_batterie(critique=False)

            # Descente critique → encore plus agressif
            if pct <= SEUIL_CRITIQUE:
                msg = f"🚨 {pct}% – Branchez le chargeur !"
                print(f"  ⚠ CRITIQUE : {msg}")
                notifier("🚨 Batterie CRITIQUE", msg, "critical")
                activer_mode_batterie(critique=True)
                tuer_processus_gourmands(seuil_cpu=CPU_MAX_CRITIQUE)

            elif pct <= SEUIL_FAIBLE:
                # Luminosité encore plus basse
                set_luminosite(30)
                tuer_processus_gourmands(seuil_cpu=CPU_MAX_CRITIQUE)

            else:
                tuer_processus_gourmands(seuil_cpu=CPU_MAX_BATTERIE)

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    try:
        boucle_principale()
    except KeyboardInterrupt:
        print("\n[INFO] Battery Manager arrêté. 👋")
