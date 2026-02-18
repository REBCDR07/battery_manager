```
 ██████╗  █████╗ ████████╗████████╗███████╗██████╗ ██╗   ██╗
 ██╔══██╗██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝██╔══██╗╚██╗ ██╔╝
 ██████╔╝███████║   ██║      ██║   █████╗  ██████╔╝ ╚████╔╝ 
 ██╔══██╗██╔══██║   ██║      ██║   ██╔══╝  ██╔══██╗  ╚██╔╝  
 ██████╔╝██║  ██║   ██║      ██║   ███████╗██║  ██║   ██║   
 ╚═════╝ ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝   ╚═╝   

 ███╗   ███╗ █████╗ ███╗   ██╗ █████╗  ██████╗ ███████╗██████╗ 
 ████╗ ████║██╔══██╗████╗  ██║██╔══██╗██╔════╝ ██╔════╝██╔══██╗
 ██╔████╔██║███████║██╔██╗ ██║███████║██║  ███╗█████╗  ██████╔╝
 ██║╚██╔╝██║██╔══██║██║╚██╗██║██╔══██║██║   ██║██╔══╝  ██╔══██╗
 ██║ ╚═╝ ██║██║  ██║██║ ╚████║██║  ██║╚██████╔╝███████╗██║  ██║
 ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝
```

> by [REBCDR07](https://github.com/REBCDR07) · [battery_manager](https://github.com/REBCDR07/battery_manager)

---

```
 ██████╗  █████╗ ████████╗████████╗███████╗██████╗ ██╗   ██╗
 ██╔══██╗██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝██╔══██╗╚██╗ ██╔╝
 ██████╔╝███████║   ██║      ██║   █████╗  ██████╔╝ ╚████╔╝
 ██╔══██╗██╔══██║   ██║      ██║   ██╔══╝  ██╔══██╗  ╚██╔╝
 ██████╔╝██║  ██║   ██║      ██║   ███████╗██║  ██║   ██║
 ╚═════╝ ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝   ╚═╝

 ███╗   ███╗ █████╗ ███╗   ██╗ █████╗  ██████╗ ███████╗██████╗
 ████╗ ████║██╔══██╗████╗  ██║██╔══██╗██╔════╝ ██╔════╝██╔══██╗
 ██╔████╔██║███████║██╔██╗ ██║███████║██║  ███╗█████╗  ██████╔╝
 ██║╚██╔╝██║██╔══██║██║╚██╗██║██╔══██║██║   ██║██╔══╝  ██╔══██╗
 ██║ ╚═╝ ██║██║  ██║██║ ╚████║██║  ██║╚██████╔╝███████╗██║  ██║
 ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝

                🔋 Linux – Mode Endurance MAX 🔋
         github.com/REBCDR07/battery_manager
```

# 🔋 Battery Manager Linux – Mode Endurance MAX

> Script Python de gestion intelligente de la batterie sous Linux.  
> Objectif : **maximiser l'autonomie** en optimisant automatiquement le système dès la déconnexion du chargeur.

---

## ✨ Fonctionnalités

- ⚡ **Optimisation immédiate** dès le débranchement du chargeur (pas d'attente d'un seuil bas)
- 🧠 **Gouverneur CPU adaptatif** – bascule entre `powersave` et `performance` automatiquement
- 🚀 **Turbo Boost** – désactivé sur batterie pour réduire la chaleur et la conso
- 📶 **Wi-Fi Power Save** – mode économie Wi-Fi activé automatiquement
- 🦷 **Bluetooth** – bloqué sur batterie, rétabli au branchement
- 💾 **Disque dur** – niveau APM réduit pour limiter les accès inutiles
- 🖥️ **Luminosité** – réduite à 45% sur batterie, 25% en mode critique
- 🔪 **Processus gourmands** – les processus dépassant le seuil CPU sont automatiquement terminés
- 🔔 **Notifications bureau** – alertes visuelles à chaque changement d'état (compatible `sudo`)
- ⏱️ **Estimation de l'autonomie restante** – calculée en temps réel à partir de la consommation observée

---

## 🖥️ Compatibilité

| Élément | Requis |
|---|---|
| OS | Linux (Debian, Ubuntu, Arch, Fedora…) |
| Python | 3.8+ |
| Dépendance | `python3-psutil` |
| Droits | `sudo` (pour modifier le gouverneur CPU, la luminosité, etc.) |
| Outils optionnels | `iw` (Wi-Fi), `rfkill` (Bluetooth), `hdparm` (disque), `notify-send` (notifications) |

---

## 📦 Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/ton-user/battery-manager.git
cd battery-manager
```

### 2. Installer la dépendance Python

```bash
# Debian / Ubuntu / Mint
sudo apt install python3-psutil

# Arch / Manjaro
sudo pacman -S python-psutil

# Fedora
sudo dnf install python3-psutil
```

### 3. (Recommandé) Installer TLP pour une optimisation système complémentaire

```bash
sudo apt install tlp
sudo tlp start
```

### 4. Lancer le script

```bash
sudo python3 battery_manager.py
```

> ⚠️ Le `sudo` est obligatoire pour modifier le gouverneur CPU, la luminosité et bloquer le Bluetooth.  
> Sans `sudo`, la surveillance et les notifications fonctionnent quand même, mais les optimisations système sont désactivées.

---

## ⚙️ Configuration

Toutes les options sont regroupées en haut du fichier `battery_manager.py` :

```python
CHECK_INTERVAL   = 30   # Secondes entre chaque vérification
SEUIL_CRITIQUE   = 10   # % → actions d'urgence (luminosité 25%, kill agressif)
SEUIL_FAIBLE     = 20   # % → luminosité encore plus basse

CPU_MAX_BATTERIE = 60   # % CPU max tolérée en mode endurance
CPU_MAX_CRITIQUE = 35   # % CPU max en mode critique

PROCESSUS_PROTEGE = {
    "python3", "bash", "systemd", "Xorg", ...
    # Ajoute ici les applis à ne jamais tuer (ex: "code", "firefox")
}
```

---

## 📊 Comportement selon l'état de la batterie

| État | % batterie | Actions déclenchées |
|---|---|---|
| 🔌 Chargeur branché | — | Mode `performance`, Turbo ON, Wi-Fi normal, BT ON, luminosité 100% |
| 🟢 Sur batterie | > 20% | Mode `powersave`, Turbo OFF, Wi-Fi éco, BT bloqué, luminosité 45%, surveillance CPU |
| 🟡 Batterie faible | ≤ 20% | Luminosité réduite à 30%, kill processus renforcé |
| 🔴 Batterie critique | ≤ 10% | Luminosité 25%, kill agressif, notification urgente |

---

## 🖨️ Exemple de sortie terminal

```
══════════════════════════════════════════════════════════
  🔋 Battery Manager – Mode Endurance MAX
  Optimisation immédiate dès débranchement
  Critique : 10% | Faible : 20%
══════════════════════════════════════════════════════════
[16:38:24] 🔌  54.2% | Secteur ⚡       | branché 🔌
[16:38:55] 🟢  53.9% | Endurance 🌿    | ~3h47 restantes
  [CPU] Gouverneur → powersave
  [TURBO] Intel → OFF
  [WIFI] Power save → ON (wlp2s0)
  [BT] Bluetooth → OFF (bloqué)
  [ÉCRAN] Luminosité → 45%
[16:39:25] 🟢  53.1% | Endurance 🌿    | ~3h52 restantes
```

---

## 🔧 Dépannage

**Le gouverneur CPU ne change pas**  
→ Relance le script avec `sudo`.

**Les notifications n'apparaissent pas**  
→ `notify-send` doit être installé : `sudo apt install libnotify-bin`

**Erreur `iw` ou `rfkill` introuvable**  
→ Installe-les : `sudo apt install iw rfkill`

**La luminosité ne change pas**  
→ Vérifie que `/sys/class/backlight/` existe sur ton système. Certains pilotes graphiques exposent la luminosité différemment.

---

## 📄 Licence

MIT – libre d'utilisation, de modification et de distribution.

---

*Développé pour une utilisation nomade sans accès permanent au secteur. 🌍*
