# ============================================================
# SAILU CONVERTER V4
# ============================================================
#
# ÉQUIPE DU PROJET
# Matthieu Farcot : Développeur senior et responsable du projet
#                    Lycée Louis de Cormontaigne – Metz
# Moadh Kamel      : Développeur junior, élève de première Bac Pro CIEL
#                    Lycée Louis de Cormontaigne – Metz
#
# Année : 2026
# Licence : GNU Affero General Public License v3.0 (AGPL-3.0-only)
# SPDX-License-Identifier: AGPL-3.0-only
#
# Description :
# Application de récupération et de conversion des fichiers
# vidéo .media de caméras SAILU vers le format MP4.
#
# Travaux : analyse du format, reverse engineering, détection du
# flux HEVC, conversion FFmpeg et journalisation.
# ============================================================


import os
import sys
import re
import json
import time
import hashlib
import logging
import threading
import subprocess
import shutil
import queue
import traceback

from pathlib import Path
from logging.handlers import RotatingFileHandler
from datetime import datetime

import tkinter as tk
from tkinter import ttk, filedialog, messagebox


# ============================================================
# CONFIGURATION
# ============================================================

APP_NAME = "SAILU Converter V4"
VIDEO_EXTENSION = ".media"
OUTPUT_FOLDER_NAME = "MP4"

# Cadence observée sur les premiers fichiers analysés.
FPS = "15"

CRF = "20"
PRESET = "medium"

APP_DIR = Path(__file__).resolve().parent
LOG_DIR = APP_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

SUPPORTED_FORMAT_MARKER = b"\x00\x00\x00\x01\x40\x01"

# Logo de l'application (placé à côté du script).
LOGO_PATH = APP_DIR / "logo.jpg"
# Icône Windows (doit être un fichier .ico généré à partir du logo)
ICON_PATH = APP_DIR / "logo.ico"

# ============================================================
# LOGGING
# ============================================================

logger = logging.getLogger("SAILU")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

for filename, level in [
    ("application.log", logging.INFO),
    ("conversion.log", logging.DEBUG),
    ("errors.log", logging.ERROR),
    ("crash.log", logging.ERROR),
]:

    handler = RotatingFileHandler(
        LOG_DIR / filename,
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )

    handler.setLevel(level)
    handler.setFormatter(formatter)

    logger.addHandler(handler)


def global_exception_handler(exc_type, exc_value, exc_traceback):

    logger.critical(
        "CRASH APPLICATION",
        exc_info=(exc_type, exc_value, exc_traceback)
    )


sys.excepthook = global_exception_handler


if hasattr(threading, "excepthook"):

    def thread_exception_handler(args):

        logger.critical(
            "CRASH THREAD",
            exc_info=(
                args.exc_type,
                args.exc_value,
                args.exc_traceback
            )
        )

    threading.excepthook = thread_exception_handler


# ============================================================
# APPLICATION
# ============================================================

class SAILUConverter:

    def __init__(self, root):

        self.root = root

        self.root.title(APP_NAME)
        self.root.geometry("1050x760")
        self.root.minsize(850, 620)

        self.source_root = None
        self.output_root = None

        self.files = []

        self.events = queue.Queue()

        self.worker = None
        self.cancel_event = threading.Event()

        self.is_scanning = False
        self.is_converting = False

        self.success_count = 0
        self.error_count = 0
        self.skipped_count = 0

        self.current_index = 0
        self.current_file = ""

        self.manifest = {}

        # Références pour éviter le garbage collector sur les images.
        self.logo_image = None
        self.logo_small = None
        self.logo_footer = None
        self.logo_icon = None

        self.ffmpeg = (
            shutil.which("ffmpeg")
            or str(APP_DIR / "ffmpeg.exe")
        )

        if not Path(self.ffmpeg).is_file():
            self.ffmpeg = None

        # On applique l'icône de la fenêtre AVANT de créer l'interface
        self.set_window_icon()

        self.create_interface()

        self.root.after(100, self.process_events)

        logger.info("=" * 60)
        logger.info("Démarrage de %s", APP_NAME)
        logger.info("FFmpeg : %s", self.ffmpeg)
        logger.info("Logo : %s", LOGO_PATH)

        if not self.ffmpeg:
            self.log("FFmpeg introuvable.")

    # ========================================================
    # ICÔNE DE LA FENÊTRE (Windows)
    # ========================================================

    def set_window_icon(self):
        """Configure l'icône de la barre des tâches Windows avec le .ico"""
        if ICON_PATH.is_file():
            try:
                # Sur Windows, iconbitmap avec un .ico est la méthode la plus fiable
                self.root.iconbitmap(default=str(ICON_PATH))
                logger.info("Icône Windows (.ico) chargée avec succès.")
                return
            except Exception as e:
                logger.warning("Erreur avec .ico : %s", e)

        # Fallback : Si pas de .ico, on tente avec l'image Pillow
        logger.info("Pas de logo.ico trouvé, utilisation du fallback.")
        self.logo_icon = self.load_logo(64)
        if self.logo_icon is not None:
            try:
                self.root.iconphoto(True, self.logo_icon)
                self.root.wm_iconphoto(True, self.logo_icon)
            except Exception:
                pass

    # ========================================================
    # LOGO (chargement et redimensionnement)
    # ========================================================

    def load_logo(self, max_height):
        """Charge et redimensionne le logo de manière très robuste."""
        if not LOGO_PATH.is_file():
            print(f"ERREUR : Le fichier {LOGO_PATH} n'existe pas.")
            logger.error("Logo introuvable : %s", LOGO_PATH)
            return None

        try:
            # On force l'utilisation de Pillow (bien meilleur pour les JPG)
            from PIL import Image, ImageTk

            image = Image.open(LOGO_PATH)
            
            # On s'assure que l'image est bien en RGB
            image = image.convert("RGB")

            # Calcul du redimensionnement
            ratio = max_height / float(image.height)
            if ratio < 1:
                new_width = max(1, int(image.width * ratio))
                image = image.resize((new_width, max_height), Image.Resampling.LANCZOS)

            print(f"SUCCÈS : Logo chargé ({image.width}x{image.height})")
            return ImageTk.PhotoImage(image)

        except ImportError:
            print("ERREUR : Pillow n'est pas installé. Faites 'pip install Pillow'.")
            logger.warning("Pillow non installé pour le logo.")
            
            # Fallback Tkinter basique (si Pillow n'est vraiment pas là)
            try:
                image = tk.PhotoImage(file=str(LOGO_PATH))
                factor = max(1, image.height() // max_height)
                if factor > 1:
                    image = image.subsample(factor, factor)
                return image
            except Exception as e:
                print(f"ERREUR Tkinter natif : {e}")
                logger.error("Erreur Tkinter natif logo : %s", e)
                return None

        except Exception as e:
            print(f"ERREUR Pillow : {e}")
            logger.exception("Impossible de charger le logo avec Pillow.")
            return None

    # ========================================================
    # INTERFACE
    # ========================================================

    def create_interface(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Title.TLabel",
            font=("Segoe UI", 23, "bold")
        )

        style.configure(
            "Subtitle.TLabel",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Action.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

        style.configure(
            "Horizontal.TProgressbar",
            thickness=16
        )

        main = ttk.Frame(
            self.root,
            padding=18
        )

        main.pack(fill="both", expand=True)

        # ====================================================
        # HEADER avec grand logo
        # ====================================================

        header = ttk.Frame(main)
        header.pack(fill="x", pady=(0, 12))

        self.logo_image = self.load_logo(110)

        if self.logo_image is not None:

            ttk.Label(
                header,
                image=self.logo_image
            ).pack(side="left", padx=(0, 18))

        else:

            self.log(
                "Logo introuvable ou illisible : logo.jpg"
            )

        header_text = ttk.Frame(header)
        header_text.pack(side="left", fill="x", expand=True)

        ttk.Label(
            header_text,
            text="SAILU Converter",
            style="Title.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            header_text,
            text="Advanced camera media recovery and conversion",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(2, 6))

        ttk.Label(
            header_text,
            text="Équipe du projet",
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        ttk.Label(
            header_text,
            text="Matthieu Farcot — Développeur senior et responsable du projet",
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        ttk.Label(
            header_text,
            text="Moadh Kamel — Développeur junior, élève de première Bac Pro CIEL",
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        ttk.Label(
            header_text,
            text="Lycée Louis de Cormontaigne – Metz",
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        ttk.Label(
            header_text,
            text="Licence GNU AGPL v3.0",
            font=("Segoe UI", 8, "italic")
        ).pack(anchor="w", pady=(2, 0))

        # ====================================================
        # SOURCE
        # ====================================================

        source_frame = ttk.LabelFrame(
            main,
            text=" Carte SD / Dossier source ",
            padding=10
        )

        source_frame.pack(fill="x", pady=5)

        self.source_var = tk.StringVar(
            value="Aucun dossier sélectionné"
        )

        ttk.Entry(
            source_frame,
            textvariable=self.source_var,
            state="readonly"
        ).pack(
            side="left",
            fill="x",
            expand=True
        )

        self.source_button = ttk.Button(
            source_frame,
            text="Choisir la racine",
            command=self.choose_source
        )

        self.source_button.pack(
            side="right",
            padx=(8, 0)
        )

        # ====================================================
        # ACTIONS
        # ====================================================

        actions = ttk.Frame(main)
        actions.pack(fill="x", pady=10)

        self.scan_button = ttk.Button(
            actions,
            text="SCANNER TOUT LE DOSSIER",
            command=self.start_scan,
            style="Action.TButton"
        )

        self.scan_button.pack(side="left")

        self.convert_button = ttk.Button(
            actions,
            text="CONVERTIR TOUT",
            command=self.start_conversion,
            style="Action.TButton"
        )

        self.convert_button.pack(
            side="left",
            padx=8
        )

        self.cancel_button = ttk.Button(
            actions,
            text="ARRÊTER",
            command=self.cancel,
            state="disabled"
        )

        self.cancel_button.pack(side="right")

        # ====================================================
        # STATISTIQUES
        # ====================================================

        stats = ttk.LabelFrame(
            main,
            text=" Statistiques ",
            padding=12
        )

        stats.pack(fill="x", pady=5)

        self.total_var = tk.StringVar(value="0")
        self.success_var = tk.StringVar(value="0")
        self.error_var = tk.StringVar(value="0")
        self.skip_var = tk.StringVar(value="0")

        stat_grid = ttk.Frame(stats)
        stat_grid.pack(fill="x")

        self.create_stat(stat_grid, "Détectées", self.total_var, 0)
        self.create_stat(stat_grid, "Réussies", self.success_var, 1)
        self.create_stat(stat_grid, "Erreurs", self.error_var, 2)
        self.create_stat(stat_grid, "Ignorées", self.skip_var, 3)

        # ====================================================
        # FICHIER ACTUEL
        # ====================================================

        ttk.Label(
            main,
            text="Fichier actuel",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(12, 4))

        self.current_var = tk.StringVar(
            value="En attente"
        )

        ttk.Label(
            main,
            textvariable=self.current_var
        ).pack(anchor="w")

        # ====================================================
        # PROGRESSION
        # ====================================================

        ttk.Label(
            main,
            text="Progression globale",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(12, 4))

        self.progress = ttk.Progressbar(
            main,
            maximum=100,
            mode="determinate"
        )

        self.progress.pack(fill="x")

        self.progress_var = tk.StringVar(
            value="0 %"
        )

        ttk.Label(
            main,
            textvariable=self.progress_var
        ).pack(anchor="e", pady=3)

        self.status_var = tk.StringVar(
            value="Prêt."
        )

        ttk.Label(
            main,
            textvariable=self.status_var
        ).pack(anchor="w", pady=5)

        # ====================================================
        # JOURNAL
        # ====================================================

        log_frame = ttk.LabelFrame(
            main,
            text=" Journal en direct ",
            padding=8
        )

        log_frame.pack(
            fill="both",
            expand=True,
            pady=(12, 5)
        )

        self.log_box = tk.Text(
            log_frame,
            height=12,
            font=("Consolas", 9),
            wrap="word",
            state="disabled"
        )

        self.log_box.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = ttk.Scrollbar(
            log_frame,
            command=self.log_box.yview
        )

        scrollbar.pack(side="right", fill="y")

        self.log_box.configure(
            yscrollcommand=scrollbar.set
        )

        # ====================================================
        # FOOTER avec petit logo
        # ====================================================

        footer = ttk.Frame(main)
        footer.pack(fill="x", pady=5)

        # Petit logo à gauche du footer.
        self.logo_footer = self.load_logo(28)

        if self.logo_footer is not None:

            ttk.Label(
                footer,
                image=self.logo_footer
            ).pack(side="left", padx=(0, 10))

        ttk.Button(
            footer,
            text="Ouvrir MP4",
            command=self.open_output
        ).pack(side="left")

        ttk.Button(
            footer,
            text="Ouvrir les logs",
            command=self.open_logs
        ).pack(side="left", padx=8)

        ttk.Button(
            footer,
            text="Réinitialiser la liste",
            command=self.reset
        ).pack(side="right")

    def create_stat(self, parent, label, variable, column):

        frame = ttk.Frame(parent)
        frame.grid(
            row=0,
            column=column,
            padx=15,
            sticky="w"
        )

        ttk.Label(
            frame,
            text=label
        ).pack(anchor="w")

        ttk.Label(
            frame,
            textvariable=variable,
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")

    # ========================================================
    # LOGGING UI
    # ========================================================

    def log(self, message):

        logger.info(message)

        if not hasattr(self, "log_box"):
            return

        self.log_box.configure(state="normal")

        self.log_box.insert(
            "end",
            f"{datetime.now():%H:%M:%S} | {message}\n"
        )

        self.log_box.see("end")

        # Limiter la mémoire de l'interface.
        lines = int(self.log_box.index("end-1c").split(".")[0])

        if lines > 1500:
            self.log_box.delete("1.0", "300.0")

        self.log_box.configure(state="disabled")

    # ========================================================
    # SOURCE
    # ========================================================

    def choose_source(self):

        if self.is_scanning or self.is_converting:
            return

        folder = filedialog.askdirectory(
            title="Sélectionner la racine de la carte SD"
        )

        if not folder:
            return

        self.source_root = Path(folder)
        self.output_root = self.source_root / OUTPUT_FOLDER_NAME

        self.source_var.set(str(self.source_root))

        self.files.clear()

        self.total_var.set("0")

        self.log("Source sélectionnée : " + str(self.source_root))

        self.log("Destination prévue : " + str(self.output_root))

    # ========================================================
    # SCAN RECURSIF
    # ========================================================

    def start_scan(self):

        if self.is_scanning or self.is_converting:
            return

        if not self.source_root:

            messagebox.showwarning(
                "Source manquante",
                "Sélectionne d'abord la racine de ta carte SD."
            )

            return

        self.is_scanning = True

        self.files.clear()

        self.scan_button.configure(state="disabled")
        self.convert_button.configure(state="disabled")
        self.source_button.configure(state="disabled")

        self.total_var.set("Recherche...")
        self.status_var.set("Analyse récursive en cours...")

        self.log("Début du scan récursif.")

        self.worker = threading.Thread(
            target=self.scan_worker,
            daemon=True
        )

        self.worker.start()

    def scan_worker(self):

        found = []

        errors = 0

        output_resolved = os.path.normcase(
            os.path.abspath(self.output_root)
        )

        def scan_error(error):

            nonlocal errors

            errors += 1

            logger.warning(
                "Impossible de lire un dossier : %s",
                error
            )

            self.events.put((
                "log",
                "Accès impossible : " + str(error)
            ))

        try:

            for current, dirs, filenames in os.walk(
                self.source_root,
                topdown=True,
                onerror=scan_error,
                followlinks=False
            ):

                # Ne jamais scanner les vidéos déjà générées.
                dirs[:] = [
                    directory
                    for directory in dirs
                    if os.path.normcase(
                        os.path.abspath(
                            os.path.join(current, directory)
                        )
                    ) != output_resolved
                    and not os.path.islink(
                        os.path.join(current, directory)
                    )
                ]

                for filename in filenames:

                    if filename.lower().endswith(
                        VIDEO_EXTENSION
                    ):

                        full_path = Path(current) / filename

                        found.append(str(full_path))

                # Mise à jour périodique du compteur.
                if len(found) % 100 == 0 and found:

                    self.events.put((
                        "scan_count",
                        len(found)
                    ))

            found.sort(
                key=lambda value: value.lower()
            )

            self.events.put((
                "scan_done",
                (found, errors)
            ))

        except Exception:

            logger.exception("Erreur pendant le scan.")

            self.events.put((
                "fatal",
                "Erreur pendant le scan. Consulte logs/errors.log."
            ))

    # ========================================================
    # MANIFEST / REPRISE
    # ========================================================

    def manifest_path(self):

        return self.output_root / ".sailu_state.json"

    def load_manifest(self):

        self.output_root.mkdir(
            parents=True,
            exist_ok=True
        )

        path = self.manifest_path()

        if not path.exists():

            self.manifest = {}
            return

        try:

            with open(path, "r", encoding="utf-8") as file:
                self.manifest = json.load(file)

            if not isinstance(self.manifest, dict):
                self.manifest = {}

        except Exception:

            logger.exception(
                "Impossible de lire le fichier de reprise."
            )

            self.manifest = {}

    def save_manifest(self):

        path = self.manifest_path()

        temporary = path.with_suffix(".tmp")

        try:

            with open(
                temporary,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.manifest,
                    file,
                    indent=2,
                    ensure_ascii=False
                )

            os.replace(temporary, path)

        except Exception:

            logger.exception(
                "Impossible de sauvegarder l'état des conversions."
            )

    def file_key(self, source):

        return str(Path(source).resolve()).lower()

    def already_converted(self, source, output):

        key = self.file_key(source)

        entry = self.manifest.get(key)

        if not entry:
            return False

        try:

            stat = os.stat(source)

            same_source = (
                entry.get("size") == stat.st_size
                and entry.get("mtime") == stat.st_mtime
            )

            return (
                same_source
                and entry.get("status") == "success"
                and output.exists()
                and output.stat().st_size > 1000
            )

        except OSError:

            return False

    # ========================================================
    # NOM DE FICHIER UNIQUE
    # ========================================================

    def make_output_name(self, source):

        relative = Path(source).relative_to(
            self.source_root
        )

        # Le chemin relatif permet de distinguer les fichiers
        # portant le même nom dans différents dossiers.
        parts = list(relative.parts)

        readable = "__".join(parts)

        readable = re.sub(
            r'[<>:"/\\|?*\x00-\x1f]',
            "_",
            readable
        )

        readable = readable.removesuffix(
            VIDEO_EXTENSION
        )

        digest = hashlib.sha1(
            str(relative).encode("utf-8")
        ).hexdigest()[:10]

        readable = readable[:160]

        return f"{readable}_{digest}.mp4"

    # ========================================================
    # DETECTION DU FORMAT
    # ========================================================

    def find_header(self, source):

        with open(source, "rb") as file:

            data = file.read(4096)

        if len(data) < 30:

            raise ValueError(
                "Fichier trop petit."
            )

        # Format observé sur les échantillons de la caméra.
        if data[24:30] == SUPPORTED_FORMAT_MARKER:

            return 24

        # Recherche de secours.
        position = data.find(
            SUPPORTED_FORMAT_MARKER
        )

        if 0 <= position <= 1024:

            return position

        raise ValueError(
            "Format non reconnu : marqueur HEVC introuvable."
        )

    # ========================================================
    # CONVERSION
    # ========================================================

    def start_conversion(self):

        if self.is_scanning or self.is_converting:
            return

        if not self.files:

            messagebox.showwarning(
                "Aucune vidéo",
                "Scanne d'abord le dossier source."
            )

            return

        if not self.ffmpeg:

            messagebox.showerror(
                "FFmpeg absent",
                "Installe FFmpeg ou place ffmpeg.exe à côté du programme."
            )

            return

        self.cancel_event.clear()

        self.success_count = 0
        self.error_count = 0
        self.skipped_count = 0

        self.current_index = 0

        self.is_converting = True

        self.convert_button.configure(state="disabled")
        self.scan_button.configure(state="disabled")
        self.source_button.configure(state="disabled")
        self.cancel_button.configure(state="normal")

        self.worker = threading.Thread(
            target=self.convert_worker,
            daemon=True
        )

        self.worker.start()

    def cancel(self):

        self.cancel_event.set()

        self.status_var.set(
            "Arrêt demandé. Le fichier actuel sera interrompu..."
        )

        self.log("Demande d'arrêt reçue.")

    def convert_worker(self):

        total = len(self.files)

        try:

            self.load_manifest()

            self.log("Démarrage de la conversion.")
            self.log(f"Nombre de fichiers : {total}")

            for index, source_string in enumerate(
                self.files,
                start=1
            ):

                if self.cancel_event.is_set():
                    break

                source = Path(source_string)

                self.current_index = index

                output = (
                    self.output_root
                    / self.make_output_name(source)
                )

                self.events.put((
                    "current",
                    f"{index}/{total} : {source.name}"
                ))

                # Reprise : ignorer les vidéos déjà terminées.
                if self.already_converted(source, output):

                    self.skipped_count += 1

                    self.events.put((
                        "stats",
                        (
                            self.success_count,
                            self.error_count,
                            self.skipped_count
                        )
                    ))

                    self.events.put((
                        "log",
                        "Déjà converti : " + source.name
                    ))

                    continue

                try:

                    self.convert_one(
                        source,
                        output,
                        index,
                        total
                    )

                    if self.cancel_event.is_set():
                        break

                    self.success_count += 1

                    stat = source.stat()

                    self.manifest[
                        self.file_key(source)
                    ] = {
                        "status": "success",
                        "output": str(output),
                        "size": stat.st_size,
                        "mtime": stat.st_mtime,
                        "date": datetime.now().isoformat()
                    }

                    self.save_manifest()

                    self.events.put((
                        "log",
                        "Conversion réussie : " + output.name
                    ))

                except Exception as error:

                    self.error_count += 1

                    logger.exception(
                        "Échec de conversion : %s",
                        source
                    )

                    self.manifest[
                        self.file_key(source)
                    ] = {
                        "status": "error",
                        "error": str(error),
                        "date": datetime.now().isoformat()
                    }

                    self.save_manifest()

                    self.events.put((
                        "log",
                        f"ERREUR : {source.name} : {error}"
                    ))

                self.events.put((
                    "stats",
                    (
                        self.success_count,
                        self.error_count,
                        self.skipped_count
                    )
                ))

                self.events.put((
                    "progress",
                    index / total * 100
                ))

            self.save_manifest()

            self.events.put((
                "conversion_done",
                (
                    self.success_count,
                    self.error_count,
                    self.skipped_count,
                    self.cancel_event.is_set()
                )
            ))

        except Exception:

            logger.exception(
                "Crash du processus de conversion."
            )

            self.events.put((
                "fatal",
                "Erreur générale de conversion. Consulte les logs."
            ))

            self.events.put((
                "conversion_done",
                (
                    self.success_count,
                    self.error_count,
                    self.skipped_count,
                    True
                )
            ))

    # ========================================================
    # CONVERSION D'UN FICHIER
    # ========================================================

    def convert_one(
        self,
        source,
        output,
        index,
        total
    ):

        offset = self.find_header(source)

        # Ne jamais écraser une ancienne vidéo.
        if output.exists():

            base = output.stem

            number = 2

            while output.exists():

                output = output.with_name(
                    f"{base}_{number}.mp4"
                )

                number += 1

        self.events.put((
            "status",
            f"Conversion {index}/{total}"
        ))

        self.events.put((
            "log",
            f"Début : {source}"
        ))

        logger.info(
            "Source=%s | Offset=%s | Destination=%s",
            source,
            offset,
            output
        )

        command = [
            self.ffmpeg,

            "-hide_banner",
            "-nostdin",
            "-y",

            "-loglevel",
            "warning",

            "-stats_period",
            "0.5",

            "-skip_initial_bytes",
            str(offset),

            "-fflags",
            "+genpts",

            "-framerate",
            FPS,

            "-f",
            "hevc",

            "-i",
            str(source),

            "-an",

            "-c:v",
            "libx264",

            "-preset",
            PRESET,

            "-crf",
            CRF,

            "-pix_fmt",
            "yuv420p",

            "-r",
            FPS,

            "-fps_mode",
            "cfr",

            "-movflags",
            "+faststart",

            "-progress",
            "pipe:1",

            "-nostats",

            str(output)
        ]

        process = subprocess.Popen(
            command,

            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,

            text=True,

            encoding="utf-8",
            errors="replace",

            bufsize=1
        )

        stderr_lines = []

        def read_stderr():

            try:

                for line in process.stderr:

                    line = line.rstrip()

                    if line:

                        stderr_lines.append(line)

                        if len(stderr_lines) > 100:
                            del stderr_lines[:20]

                        logger.debug(
                            "FFmpeg | %s",
                            line
                        )

            except Exception:

                logger.exception(
                    "Erreur lecture stderr FFmpeg."
                )

        stderr_thread = threading.Thread(
            target=read_stderr,
            daemon=True
        )

        stderr_thread.start()

        try:

            for line in process.stdout:

                if self.cancel_event.is_set():

                    process.terminate()
                    break

                line = line.strip()

                if line.startswith("frame="):

                    self.events.put((
                        "status",
                        f"{source.name} | {line}"
                    ))

            # Attendre la fin du processus.
            while process.poll() is None:

                if self.cancel_event.is_set():

                    process.terminate()

                    try:
                        process.wait(timeout=5)

                    except subprocess.TimeoutExpired:

                        process.kill()
                        process.wait()

                    break

                time.sleep(0.1)

            process.wait()

            stderr_thread.join(timeout=5)

            if self.cancel_event.is_set():

                if output.exists():
                    output.unlink()

                raise InterruptedError(
                    "Conversion interrompue."
                )

            if process.returncode != 0:

                details = "\n".join(
                    stderr_lines[-20:]
                )

                raise RuntimeError(
                    f"FFmpeg code {process.returncode}\n{details}"
                )

            if not output.exists():

                raise RuntimeError(
                    "FFmpeg n'a créé aucun fichier."
                )

            if output.stat().st_size < 1000:

                raise RuntimeError(
                    "Le fichier MP4 généré est trop petit."
                )

        except Exception:

            if process.poll() is None:

                process.kill()
                process.wait()

            stderr_thread.join(timeout=2)

            if output.exists():
                output.unlink()

            raise

        finally:

            try:
                process.stdout.close()
            except Exception:
                pass

            try:
                process.stderr.close()
            except Exception:
                pass

    # ========================================================
    # EVENTS
    # ========================================================

    def process_events(self):

        try:

            while True:

                kind, value = self.events.get_nowait()

                if kind == "log":

                    self.log(value)

                elif kind == "status":

                    self.status_var.set(value)

                elif kind == "current":

                    self.current_var.set(value)

                elif kind == "scan_count":

                    self.total_var.set(
                        str(value)
                    )

                elif kind == "stats":

                    success, errors, skipped = value

                    self.success_var.set(str(success))
                    self.error_var.set(str(errors))
                    self.skip_var.set(str(skipped))

                elif kind == "progress":

                    self.progress["value"] = value

                    self.progress_var.set(
                        f"{value:.2f} %"
                    )

                elif kind == "scan_done":

                    found, errors = value

                    self.files = found

                    self.total_var.set(str(len(found)))

                    self.is_scanning = False

                    self.scan_button.configure(state="normal")
                    self.convert_button.configure(state="normal")
                    self.source_button.configure(state="normal")

                    self.status_var.set(
                        f"Scan terminé : {len(found)} vidéo(s) trouvée(s)."
                    )

                    self.log(
                        f"Scan terminé : {len(found)} fichiers."
                    )

                    self.log(
                        f"Dossiers illisibles : {errors}"
                    )

                elif kind == "fatal":

                    self.log(value)

                    messagebox.showerror(
                        "Erreur",
                        value
                    )

                elif kind == "conversion_done":

                    success, errors, skipped, cancelled = value

                    self.is_converting = False

                    self.convert_button.configure(state="normal")
                    self.scan_button.configure(state="normal")
                    self.source_button.configure(state="normal")
                    self.cancel_button.configure(state="disabled")

                    if cancelled:

                        self.status_var.set(
                            "Conversion interrompue."
                        )

                    else:

                        self.status_var.set(
                            "Toutes les conversions sont terminées."
                        )

                    self.log("=" * 45)

                    self.log(
                        f"Réussies : {success}"
                    )

                    self.log(
                        f"Erreurs : {errors}"
                    )

                    self.log(
                        f"Ignorées : {skipped}"
                    )

                    self.log("=" * 45)

                    messagebox.showinfo(
                        "SAILU Converter",
                        f"Réussies : {success}\n"
                        f"Erreurs : {errors}\n"
                        f"Ignorées : {skipped}"
                    )

        except queue.Empty:
            pass

        self.root.after(
            100,
            self.process_events
        )

    # ========================================================
    # OUTILS
    # ========================================================

    def open_output(self):

        if not self.output_root:

            messagebox.showinfo(
                "Destination",
                "Sélectionne d'abord un dossier source."
            )

            return

        self.output_root.mkdir(
            parents=True,
            exist_ok=True
        )

        os.startfile(str(self.output_root))

    def open_logs(self):

        os.startfile(str(LOG_DIR))

    def reset(self):

        if self.is_scanning or self.is_converting:
            return

        self.files.clear()

        self.total_var.set("0")
        self.success_var.set("0")
        self.error_var.set("0")
        self.skip_var.set("0")

        self.progress["value"] = 0
        self.progress_var.set("0 %")

        self.current_var.set("En attente")

        self.status_var.set("Liste réinitialisée.")

        self.log("Liste réinitialisée.")


# ============================================================
# MAIN
# ============================================================

def main():

    root = tk.Tk()

    try:

        root.tk.call(
            "tk",
            "scaling",
            1.15
        )

    except tk.TclError:
        pass

    app = SAILUConverter(root)

    root.mainloop()


if __name__ == "__main__":

    try:

        main()

    except Exception:

        logger.exception(
            "CRASH PRINCIPAL"
        )

        raise