import re

# ───────────── Валюта бағамы (қолмен жаңартып тұр) ─────────────
USD_KZT = 500    # 1 USD = ? тенге
USD_RUB = 82.37   # 1 USD = ? рубль


def _n(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


# ───────────── Өнімдер тізімі ─────────────
# (санат, көрінетін аты, premium emoji ID, API-дағы атаулар (қаласаң))
# aliases болмаса, API-дағы product_name осы көрінетін атпен бірдей деп іздейді
CATALOG = [
    # ───── NON ROOT ─────
("NONROOT", "DRIP WIRE ANDROID", "5789935155632151161",
 ["DRIP WIRE EXTRANAL NON ROOT SAFE"]),
("NONROOT", "REZZX ANDROID", "6309715220235298019",
 ["REZZX ANDROID OR IOS"]),
("NONROOT", "DRIP CLIENT APK", "5789935155632151161", 
 ["DIP CLIENT APK MOD"]),
("NONROOT", "AIMHACK ANDROID", "6082561130163609059",
 ["AIM HACK ANDROID IOS"] ),
("NONROOT", "MYTH ANDROID", "6052982489259976939",
 ["MYTH ANDROID ∆ IOS"]),
("NONROOT", "VYRTX WIRE ANDROID", "6055324294408315157",
 ["VYRTX WIRE ANDROID IOS"]),
("NONROOT", "PRIMEHOOK APK", "6055345760654859808",
 ["PRIME HOOCK APK MOD"]),
("NONROOT", "HG CHEATS APK", "6179177403034640311",
 ["HG CHATS APK MOD"]),
("NONROOT", "SILENT CHEAT", "6258011527752720019",
 ["SILENT CHEAT SAFE"]),
("NONROOT", "PATO REGEDIT", "6176750480224427107",
["PATO REGEDIT PROXY"]),
("NONROOT", "SILENT APK", "6258011527752720019",
 ["SILENT CHEATS MODAPK"]),
("NONROOT", "SILENTX ANDROID", "6107106382928944986",
 ["SILENTX ANDROID + IOS"]),
("NONROOT", "ZRAX PANEL", "6113985756601000561",
 ["ZRAX PANEL NONROOT"]),
('NONROOT', 'ZYRO PANELL', '6057840775876588585',
 ["ZYRO PANEL PRO"]),

    # ───── ROOT ────
    ("ROOT", "TITAN MOD ROOT", "6318710685639386270", None),
    ("ROOT", "ZYTRON PRO ROOT ANDROID", "6287048289812491443", None),
    ("ROOT", "DRIP CLINT ROOT ANDROID", "5789935155632151161", None),
    ("ROOT", "ANGRY MOOD ROOT", "6228673228924004021", None),
    ("ROOT", "DELTA MOD ROOT", "6271731259613912589", None),
    ("ROOT", "LK TEAM ROOT+PC", "6213112047014519053", None),
    ("ROOT", "REAPER X PRO ROOT", "6181361853466157173", None),
    ("ROOT", "SCORPION MODS LITE ROOT", "6210972363027127979", None),
    ("ROOT", "SILENT CHEAT FF ROOT BRUTAL", "6055528159325985815", None),
    ("ROOT", "ST MOD ROOT", "6176922884506659834", None),
    ("ROOT", "ELITE HAXX ROOT", "6339236531915465879", None),
    ("ROOT", "DOLPHIN PLUS PRO", "6057454971849284543", None),

    # ───── PC / COMPUTER ─────
    ("PC", "GPT STREAMING PANEL", "6332192772665123190", None),
    ("PC", "DRIP AIMKILL PC", "6177010317155901114", None),
    ("PC", "VOID ABSTRAL RAGE PC", "6084789058549063916", None),
    ("PC", "VOLUME STREAMER PRO", "6332204446386234510", None),
    

    # ───── IOS / IPHONE ─────
    ("IOS", "ON FIRE IOS PLUS", "6057514817923587887",
     ["ON FIRE IOS PLUS", "ON FIRE IOS PLUS"]),
    ("IOS", "DELTA PROXY IOS", "",
     ["DELTA PROXY IOS"]),
    ("IOS", "BABA EXTERNAL IOS", "",
     ["BABA EXTERNAL IOS"]),
   ("IOS", "ZENREG EXTERNAL IOS", "",
 ["ZENREG EXTERNAL IOS"]),
("IOS", "ROYAL X EXTERNAL IOS", "",
 ["ROYAL X EXTERNAL IOS"]),
    ("IOS", "AlphaRegedit iOs", "6114095024863977054",
     ["AlphaRegedit iOs",]),
     ("IOS", "VINTAGE IOS", "",
         ["VINTAGE IOS", "VINTAGE IOS"]),
    ("IOS", "FLUORITE MAGIC IOS", "",
             ["FLUORITE MAGIC IOS", "FLUORITE MAGIC IOS"]),
    ("IOS", "Apple Certificate GBox eSign", "6055365955591085075", None),
            

    # ───── OTHER ─────
    ("OTHER", "GUILD GLORY BOT", "6176910592310256107", None),
]


# ───────────── Сату бағалары (USD) ─────────────
# hours=[(сағат, баға)], days=[(күн, баға)], text=[("API-дағы вариант аты", баға)]
def P(hours=(), days=(), text=()):
    t = {}
    for n, p in hours:
        t[("h", n)] = p
    for n, p in days:
        t[("d", n)] = p
    for k, p in text:
        t[("t", _n(k))] = p
    return t


PRICES = {
    # ───── NON ROOT ─────
    "DRIP WIRE ANDROID": P(hours=[(3, 0.10), (6, 0.15), (12, 0.29)],
                                 days=[(1, 0.40), (7, 1.61), (30, 3.68)]),
    "REZZX ANDROID": P(hours=[(1, 0.06), (2, 0.12), (3, 0.13), (6, 0.25), (12, 0.50)],
                               days=[(1, 0.92), (3, 1.82), (7, 2.88), (10, 3.28)]),
    "DRIP CLIENT APK": P(days=[(1, 0.15), (3, 0.38), (7, 0.84), (15, 1.27), (31, 1.90)]),
    "AIMHACK ANDROID": P(hours=[(1, 0.06), (3, 0.14), (6, 0.25), (12, 0.44)],
                            days=[(1, 0.58), (3, 1.04), (7, 1.84), (15, 2.88), (30, 3.45)]),
    "MYTH ANDROID": P(hours=[(1, 0.07), (3, 0.12), (6, 0.23), (12, 0.35)],
                         days=[(1, 0.44), (3, 0.75), (7, 1.50), (14, 2.30), (28, 4.37)]),
    "VYRTX WIRE ANDROID": P(hours=[(1, 0.09), (3, 0.14), (6, 0.25), (12, 0.52)],
                          days=[(1, 0.98), (3, 1.47), (30, 4.37)]),
    "PRIMEHOOK APK": P(days=[(1, 0.21), (3, 0.75), (7, 1.38)]),
    "HG CHEATS APK": P(days=[(1, 0.37), (7, 0.78), (10, 1.38), (31, 1.73)]),
    "SILENT CHEAT": P(days=[(1, 0.20), (3, 0.39), (7, 0.78), (14, 1.17), (28, 1.56)]),
    "PATO REGEDIT": P(days=[(3, 0.78), (7, 1.17), (15, 1.56), (30, 1.96)]),
    "SILENT APK": P(days=[(1, 0.16), (3, 0.36), (7, 0.70), (14, 1.17), (28, 1.96),]),
    "SILENTX ANDROID": P(hours=[(1, 0.07), (3, 0.13)]),
    "ZRAX PANEL": P(days=[(1, 0.08), (3, 0.28), (7, 0.55)]),
    'ZYRO PANELL': P(hours=[(1, 0.07), (3, 0.12), (6, 0.23)],
                                  days=[(1, 0.55), (7, 1.41)]),

    
    # ───── ROOT ─────
    "TITAN MOD ROOT": P(days=[(1, 0.23), (7, 1.04), (15, 1.73), (31, 2.30)]),
    "ZYTRON PRO ROOT ANDROID": P(days=[(1, 0.40), (7, 1.50), (15, 2.88), (31, 3.22)]),
    "DRIP CLINT ROOT ANDROID": P(days=[(1, 0.35), (7, 1.50), (31, 2.30)]),
    "ANGRY MOOD ROOT": P(days=[(1, 0.23), (7, 0.86), (15, 1.50), (31, 2.13)]),
    "DELTA MOD ROOT": P(days=[(1, 0.24), (7, 0.94), (15, 1.64), (30, 2.35)]),
    "LK TEAM ROOT+PC": P(days=[(1, 0.20), (5, 0.39), (10, 0.59), (30, 1.56)]),
    "REAPER X PRO ROOT": P(days=[(10, 0.89), (30, 2.35)]),
    "SCORPION MODS LITE ROOT": P(days=[(7, 0.78), (15, 1.56), (30, 2.35)]),
    "SILENT CHEAT FF ROOT BRUTAL": P(days=[(1, 0.20), (3, 0.39), (7, 0.78), (14, 1.17), (28, 1.56)]),
    "ST MOD ROOT": P(days=[(3, 0.31), (7, 0.59), (15, 1.37), (30, 1.96)]),
    "ELITE HAXX ROOT": P(days=[(3, 1.17), (5, 2.35), (7, 3.53)]),
    "DOLPHIN PLUS PRO": P(days=[(7, 3.92), (15, 7.83), (31, 12.54)]),

    # ───── PC ─────
    "GPT STREAMING PANEL": P(days=[(1, 0.20), (3, 0.39), (7, 0.78), (15, 1.37), (30, 1.96)]),
    "DRIP AIMKILL PC": P(days=[(1, 0.39), (7, 1.56), (15, 2.35), (30, 3.14)]),
    'VOID ABSTRAL RAGE PC': P(days= [(1, 0.39), (7, 1.37), (30, 3.14)]),
    "VOLUME STREAMER PRO": P(days= [(1, 0.20), (3, 0.39), (7, 0.78), (14, 1.56), (30, 2.74)]),

    # ───── IOS ─────
    "ON FIRE IOS PLUS": P(hours=[(1, 0.02)],
                         days=[(1, 0.06), (3, 0.09), (7, 0.14), (15, 0.15), (30, 0.17)]),
    "DELTA PROXY IOS": P(days=[(1, 1.00), (7, 2.00), (30, 4.00)]),
    "BABA EXTERNAL IOS": P(days=[(1, 0.39), (7, 1.17), (30, 1.96)]),
    "ZENREG EXTERNAL IOS": P(days=[(1, 0.20), (2, 0.39), (3, 1.17), (7, 2.35), (30, 3.53)]),
    "ROYAL X EXTERNAL IOS": P(days=[(1, 0.78), (7, 2.74), (30, 5.49)]),
    "AlphaRegedit iOs": P(hours=[(1, 0.02), (2, 0.03)],
                          days=[(1, 0.06), (3, 0.12), (7, 0.23), (10, 0.29), (15, 0.32), (31, 0.40)]),
    'VINTAGE IOS': P(days= [(1, 0.16), (7, 0.51), (31, 0.98)]),
    'FLUORITE MAGIC IOS': P(days= [(1, 0.69), (7, 2.13), (30, 3.45)]),
       "Apple Certificate GBox eSign":P(
    days=[(365, 1.50)],

    
),
    # ───── OTHER ─────
    "GUILD GLORY BOT": P(text=[("1 Basic", 1.10)]),
}


# Ресет үшін: (өнім атында кездесетін сөз, API-дағы "api" аты, кілт параметрі)
RESET_RULES = [
    ("BRMOD", "brmod", "username"),
    ("PHANTOM", "phantom", "username"),
    ("PHANTHOM", "phantom", "username"),
    ("DRIP", "drip", "key"),
]
import sqlite3

def get_all_products_from_db():
    """Базадағы API өнімдерін және админ қосқан өнімдерді біріктіру"""
    from api import get_products # Боттағы API-ді шақырамыз
    # Бұл жерде біз api.get_products() қолданамыз, бірақ ол асинхронды болғандықтан, 
    # кодтың ішінде тікелей оқимыз.
PRODUCT_PHOTOS = {
    "DRIP WIRE ANDROID": "images/drip_wire_android.png",
    "REZZX ANDROID": "images/rezzx_android.png",
    "DRIP CLIENT APK": "images/drip_client_apk.png",
    "AIMHACK ANDROID": "images/aimhack_android.png",
    "MYTH ANDROID": "images/myth_android.png",
    "VYRTX WIRE ANDROID": "images/vyrtx_wire_android.png",
    "PRIMEHOOK APK": "images/primehook_apk.png",
    "HG CHEATS APK": "images/hg_cheats_apk.png",
    "SILENT CHEAT": "images/silent_cheat.png",
    "PATO REGEDIT": "images/pato_regedit.png",
    "SILENT APK": "images/silent_cheat.png",
    "SILENTX ANDROID": "images/silent_cheat.png",
    "ZRAX PANEL": "images/zrax_panel.png",
    "ZYRO PANELL": "images/zyro_panel.png",
}