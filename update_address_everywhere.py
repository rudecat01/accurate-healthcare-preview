import re

FULL_ADDR = "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli, Ghaziabad"
MAPS_URL = "https://maps.app.goo.gl/MJFeaR4iK6EfgqxN7"

replacements = [
    ("https://share.google/bqTVFuqHYbbvPPXxb", MAPS_URL),
    ("Shop-1, Mehrauli Underpass, Near Vikranta Grand Farm House, NH-24, Mehrauli, Ghaziabad, UP – 201002", FULL_ADDR),
    ("Shop-1, Mehrauli Underpass, Near Vikranta Grand Farm House, NH-24, Mehrauli, Ghaziabad, UP", FULL_ADDR),
    ("Shop-1, Mehrauli Underpass, Near Vikranta Grand Farm House, NH-24, Mehrauli", "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli"),
    ("Shop-1, Mehrauli Underpass Clinic", "Shop No.1, NH-24 Mehrauli Clinic"),
    ("Shop-1, Mehrauli Underpass, NH-24 Clinic", FULL_ADDR),
    ("Shop-1, Mehrauli Underpass, NH-24, Ghaziabad", FULL_ADDR),
    ("Shop-1, Mehrauli Underpass on the NH-24 corridor", "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli, Ghaziabad"),
    ("NH-24, Mehrauli Underpass", "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli"),
    ("NH-24 Mehrauli Underpass", "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli"),
    ("Mehrauli Underpass (NH-24)", "Next to Landcraft Society, NH-24 Mehrauli"),
    ("Mehrauli\n                Underpass (NH-24)", "Next to Landcraft Society, NH-24 Mehrauli"),
    ("Mehrauli Underpass on NH-24", "Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli"),
    ("close to SK Vikranta Farm House", "next to Landcraft Society and close to SK Vikrant Farm House"),
]

files = [
    "index.html",
    "about.html",
    "services.html",
    "contact.html",
    "src/admin.js",
    "src/supabase.js",
]

for fn in files:
    with open(fn, "r", encoding="utf-8") as f:
        content = f.read()
    orig = content
    for old, new in replacements:
        content = content.replace(old, new)
    if content != orig:
        with open(fn, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated {fn}")
    else:
        print(f"No changes in {fn}")

# Verify zero old patterns remain
print("\n--- Verification Check ---")
bad_patterns = [r"Shop-1", r"Vikranta", r"Mehrauli Underpass", r"share\.google"]
found_any = False
for fn in files:
    with open(fn, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            for pat in bad_patterns:
                if re.search(pat, line, re.I):
                    print(f"REMAINING {pat} in {fn}:{i}: {line.strip()[:120]}")
                    found_any = True
if not found_any:
    print("ALL CLEAN: Zero old addresses or old map links remain.")
