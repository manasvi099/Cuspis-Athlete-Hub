import os
import re
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from django.urls import get_resolver, URLPattern, URLResolver

base = Path(__file__).resolve().parent
checks = []

def report(name, ok, detail=""):
    checks.append((name, ok))
    print(f"[{'PASS' if ok else 'CHECK'}] {name}: {detail}")

# 1. Django check
r = subprocess.run(
    [sys.executable, "manage.py", "check"],
    capture_output=True, text=True
)
report("Django system check", r.returncode == 0,
       (r.stdout + r.stderr).strip().replace("\n", " ")[:200])

# 2. Migration check
r = subprocess.run(
    [sys.executable, "manage.py", "showmigrations", "--plan"],
    capture_output=True, text=True
)
unapplied = [
    line.strip() for line in r.stdout.splitlines()
    if line.strip().startswith("[ ]")
]
report("Migration status", r.returncode == 0 and not unapplied,
       "All applied" if r.returncode == 0 and not unapplied
       else "Pending: " + ", ".join(unapplied[:10]))

# 3. Old green theme scan
pattern = re.compile(
    r'#16a34a|#22c55e|#15803d|#111811|#253328|#202820|'
    r'#202b1c|#11180c|#14532d|#465b31|#29351f|'
    r'151,220,115|34,197,94', re.I
)
matches = []
for folder in ("templates", "static"):
    root = base / folder
    if root.exists():
        for file in root.rglob("*"):
            if file.is_file() and file.suffix.lower() in (".html", ".css"):
                for number, line in enumerate(
                    file.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
                ):
                    if pattern.search(line):
                        matches.append(f"{file.relative_to(base)}:{number}")

report("Old green theme scan", not matches,
       "No matches" if not matches else ", ".join(matches[:10]))

# 4. Required templates
required = [
    "templates/base.html",
    "templates/home.html",
    "templates/athlete/dashboard.html",
    "templates/athlete/training_programs.html",
    "templates/athlete/fitness_classes.html",
    "templates/coach/dashboard.html",
    "templates/coach/workout_schedule.html",
    "templates/coach/athlete_progress.html",
]
missing = [f for f in required if not (base / f).is_file()]
report("Core template files", not missing,
       "All found" if not missing else "Missing: " + ", ".join(missing))

# 5. URL names
names = set()

def walk(items):
    for item in items:
        if isinstance(item, URLPattern) and item.name:
            names.add(item.name)
        elif isinstance(item, URLResolver):
            walk(item.url_patterns)

walk(get_resolver().url_patterns)

expected = [
    "home", "about", "login", "register",
    "athlete_dashboard", "training_programs",
    "fitness_classes", "coach_dashboard",
    "workout_schedule", "athlete_progress",
    "membership_plans", "my_memberships",
    "public_training_programs", "public_fitness_classes",
    "public_coaches", "contact",
]
absent = [name for name in expected if name not in names]
report("Main URL names", not absent,
       "All found" if not absent else "Missing: " + ", ".join(absent))

print("\n========== FINAL TEST SUMMARY ==========")
passed = sum(ok for _, ok in checks)
print(f"Passed: {passed}/{len(checks)}")
for name, ok in checks:
    print(f"{'PASS' if ok else 'CHECK'} - {name}")
print("========================================")
