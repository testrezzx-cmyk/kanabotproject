import re

# ───────────── Валюта бағамы (қолмен жаңартып тұр) ─────────────
USD_KZT = 460    # 1 USD = ? тенге
USD_RUB = 82.37   # 1 USD = ? рубль


def _n(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


# ───────────── Өнімдер тізімі ─────────────
# (санат, көрінетін аты, premium emoji ID, API-дағы атаулар (қаласаң))
# aliases болмаса, API-дағы product_name осы көрінетін атпен бірдей деп іздейді
CATALOG = [
    # ───── NON ROOT ─────
    ("NONROOT", "DRIP APKMOD", "5789935155632151161", None),
    ("NONROOT", "DRIP WIRE ANDROID + IOS", "5789935155632151161", None),
    ("NONROOT", "Phantom Android + IOS", "6249149038831084817",
     ["Phantom Android + IOS", "Phanthom Android + IOS"]),
    ("NONROOT", "BALAMOD ANDROID", "6314573644290859187", None),
    ("NONROOT", "XREG ANDROID+ IOS", "6084549047186628949", None),
    ("NONROOT", "ZREX ANDROID + IOS", "6113985756601000561", None),
    ("NONROOT", "HG CHEATS APKMOD SAFE NORMAL", "6258011527752720019", None),
    ("NONROOT", "RAPID CORE NON ROOT", "6269364646734471084",
     ["RAPID CORE NON ROOT", "RAPID CORE ROOT+ NON ROOT"]),
    ("NONROOT", "PATO ORANGE APKMOD", "6185844583847435637", None),
    ("NONROOT", "PUBG ZOLO ANDROID", "6057504754815213279", None),
    ("NONROOT", "XYZ CHEATS ANDROID", "6163201099651097962", None),
    ("NONROOT", "PRIME HOOK APKMOD", "6055345760654859808",
     ["PRIME HOOK APKMOD", "PRIME HOOK APKMKD"]),
    ("NONROOT", "HG PROXY ANDROID", "6179177403034640311", None),
    ("NONROOT", "SILENT CHEAT PROXY NON ROOT", "6107106382928944986", None),
    ("NONROOT", "PATO YELLOW APKMOD", "6057540261309849187", None),
    ("NONROOT", "AIM HACK ANDROID + IOS", "6082561130163609059", None),
    ('NONROOT', 'DRIP APKMOD GLOBAL', '', None),
    ('NONROOT', 'ZYRO PANELL ANDROID+ IOS', '', None),
    ('NONROOT', 'MYTH ANDROID + IOS', '', None),
    ('NONROOT', 'BR MODS APKMOD', '', None),
    ('NONROOT', 'SILENT CHEAT APKMOD', '', None),
    ('NONROOT', 'Rezzx Android + IOS', '', None),
    ('NONROOT', 'VYRTX ANDROID + IOS', '', None),
    ('NONROOT', 'LegendWire Android + IOS', '', None),

    # ───── ROOT ─────
    ("ROOT", "RAPID CORE ROOT", "6273984287788245654",
     ["RAPID CORE ROOT", "RAPID CORE ROOT+ NON ROOT"]),
    ("ROOT", "SILENT CHEAT ROOT BRUTAL", "6055528159325985815", None),
    ("ROOT", "SILENT CHEAT ROOT SAFE", "6055528159325985815", None),
    ("ROOT", "SKB MOD ROOT MOBILE", "6235487843079168234", None),
    ("ROOT", "DRIP MOBILE ROOT", "5789935155632151161", None),

    # ───── PC / COMPUTER ─────
    ("PC", "BR MODS SILENTAIM PC", "6176806052806271278", None),
    ("PC", "DUSTU AIMKILL PC", "6179007906445272674", None),
    ("PC", "Falcon Extreme Pc", "", None),
    

    # ───── IOS / IPHONE ─────
    ("IOS", "DRIP WIRE + IOS", "6057514817923587887",
     ["DRIP WIRE + IOS", "DRIP WIRE ANDROID + IOS"]),
    ("IOS", "Phantom + IOS", "6249149038831084817",
     ["Phantom + IOS", "Phanthom + IOS", "Phantom Android + IOS", "Phanthom Android + IOS"]),
    ("IOS", "ZREX + IOS", "6160968734564426582",
     ["ZREX + IOS", "ZREX ANDROID + IOS"]),
    ("IOS", "XREG + IOS", "6084549047186628949",
     ["XREG + IOS", "XREG ANDROID+ IOS"]),
    ("IOS", "VELORA EXTERNAL IOS", "6176786515000041742", None),
    ("IOS", "Flourite 8BP IOS", "6239858857066109763",
     ["Flourite 8BP IOS", "Fluorite 8BP IOS"]),
    ("IOS", "Flourite MLBB IOS", "6239858857066109763",
     ["Flourite MLBB IOS", "Fluorite MLBB IOS"]),
    ("IOS", "Cloud CODM IOS", "6057454971849284543", None),
    ("IOS", "DELTA PROXY IOS", "6215370229149605521", None),
    ("IOS", "MIGUL- INDIA PRO VERSION", "6208270648209318297", None),
    ("IOS", "MIGUL- INDIA BASIC", "6208270648209318297", None),
    ("IOS", "MIGUL - MONITE BASIC", "6208244693721948599",
     ["MIGUL - MONITE BASIC", "MIGUL - MONTIE BASIC"]),
    ("IOS", "MIGUL - MONITE PRO", "6057680595071278635",
     ["MIGUL - MONITE PRO", "MIGUL - MONTIE PRO"]),
    ("IOS", "SOPHIA CHEAT PROXY IOS", "6057515359089467488",
     ["SOPHIA CHEAT PROXY IOS", "SOPHIYA CHEAT PROXY IOS"]),
    ("IOS", "MIGUL-Vietnam BASIC", "6055312869795309310", None),
    ("IOS", "MIGUL- Vietnam PRO", "6208287643394908534", None),
    ("IOS", "AIM HACK + IOS", "6114095024863977054",
     ["AIM HACK + IOS", "AIM HACK ANDROID + IOS"]),
     ("IOS", "Vingtage IPA", "",
         ["Vingtage IPA", "Vingtage IPA"]),
    ("IOS", "Fluorite Magic One", "",
             ["Fluorite Magic One", "Fluorite Magic One"]),
    ("IOS", "GBOX ESGIN CERTIFICATE", "6055365955591085075", None),
            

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
    "DRIP APKMOD": P(days=[(1, 0.22), (3, 0.50), (7, 1.40), (15, 2.80), (30, 3.30)]),
    "DRIP WIRE ANDROID + IOS": P(hours=[(3, 0.20), (6, 0.30), (12, 0.38)],
                                 days=[(1, 0.75), (7, 3.00), (30, 6.00)]),
    "Phantom Android + IOS": P(hours=[(1, 0.14), (3, 0.29), (6, 0.40), (12, 0.70)],
                               days=[(1, 1.00), (3, 2.00), (7, 3.50), (30, 6.00)]),
    "BALAMOD ANDROID": P(hours=[(1, 0.25), (3, 0.80), (6, 1.50), (12, 3.00)],
                         days=[(1, 5.50), (2, 10.00), (3, 15.00), (7, 35.00)]),
    "XREG ANDROID+ IOS": P(hours=[(1, 0.13), (3, 0.30), (6, 0.45), (12, 0.65)],
                           days=[(1, 1.00), (3, 2.00)]),
    "ZREX ANDROID + IOS": P(days=[(1, 0.50), (3, 1.50), (7, 3.00)]),
    "HG CHEATS APKMOD SAFE NORMAL": P(days=[(1, 0.80), (3, 1.00), (7, 2.00), (10, 3.00), (30, 6.50)]),
    "RAPID CORE NON ROOT": P(days=[(1, 1.00), (7, 3.00), (14, 5.00), (30, 7.00)]),
    "PATO ORANGE APKMOD": P(days=[(3, 2.00), (7, 4.00)]),
    "PUBG ZOLO ANDROID": P(days=[(1, 0.60), (7, 2.00), (30, 5.00)]),
    "XYZ CHEATS ANDROID": P(hours=[(1, 0.50), (2, 0.80), (4, 1.00), (6, 1.20), (12, 1.50)],
                            days=[(1, 2.00), (3, 3.00)]),
    "PRIME HOOK APKMOD": P(days=[(1, 0.35), (3, 1.00), (7, 1.80), (10, 2.00)]),
    "HG PROXY ANDROID": P(hours=[(2, 0.09)],
                          days=[(1, 0.50), (3, 1.00), (7, 2.00), (10, 3.00), (15, 4.00), (30, 6.00)]),
    "SILENT CHEAT PROXY NON ROOT": P(hours=[(1, 0.12), (3, 0.20), (6, 0.30), (12, 0.40)],
                                     days=[(1, 0.50), (3, 1.00), (7, 1.20), (14, 1.50), (28, 2.00)]),
    "PATO YELLOW APKMOD": P(days=[(31, 6.00)]),
    "AIM HACK ANDROID + IOS": P(hours=[(1, 0.13), (3, 0.30), (6, 0.50), (12, 0.75)],
                                days=[(1, 1.00), (3, 2.00), (7, 3.50), (30, 5.00)]),
    'DRIP APKMOD GLOBAL': P(days=[(1, 0.54), (3, 1.09), (7, 2.18), (15, 3.27), (30, 4.36)]),
    'ZYRO PANELL ANDROID+ IOS': P(hours=[(1, 0.13), (3, 0.26), (6, 0.39), (12, 0.65)],
                                  days=[(1, 0.98), (3, 1.10), (7, 2.00), (28, 3.50)]),
    'MYTH ANDROID + IOS':  P(hours=[(1, 0.13), (3, 0.26), (6, 0.39), (12, 0.65)],
                             days=[(1, 0.98), (3, 1.10), (7, 2.00), (14, 3.00), (28, 3.50)]),
    'BR MODS APKMOD': P(days=[(1, 0.40), (10, 2.50), (30, 5.00)]),
    'SILENT CHEAT APKMOD': P(days=[(1, 0.50), (3, 1.00), (14, 3.10), (28, 5.90)]),
    'Rezzx Android + IOS': P(hours=[(1, 0.11), (2, 0.22), (3, 0.30), (6, 0.42), (12, 1.00)],
                             days=[(1, 1.74), (3, 3.27), (7, 4.00), (10, 6.00)]),
    'VYRTX ANDROID + IOS': P(hours= [(1, 0.11), (3, 0.30), (6, 0.42), (12, 1.00)],
                             days=[(1, 1.74), (3, 3.27), (7, 4.00), (30, 6.00)]),
    'LegendWire Android + IOS': P(hours= [(1, 0.11), (3, 0.30), (6, 0.42), (12, 1.00)],
                                  days=[(1,  1.74), (3, 3.27), (7, 4.00), (30, 6.00)]),

    
    # ───── ROOT ─────
    "RAPID CORE ROOT": P(days=[(1, 0.50), (7, 1.00), (14, 1.50), (30, 2.00)]),
    "SILENT CHEAT ROOT BRUTAL": P(days=[(1, 0.60), (3, 1.00), (7, 2.00), (14, 3.00), (28, 3.50)]),
    "SILENT CHEAT ROOT SAFE": P(days=[(1, 0.60), (3, 1.00), (7, 2.00), (14, 3.00), (28, 3.50)]),
    "SKB MOD ROOT MOBILE": P(days=[(1, 1.00), (3, 1.50), (7, 2.00)]),
    "DRIP MOBILE ROOT": P(days=[(1, 0.30), (7, 2.00), (30, 4.00)]),

    # ───── PC ─────
    "BR MODS SILENTAIM PC": P(days=[(1, 0.50), (10, 2.50), (30, 5.00)]),
    "DUSTU AIMKILL PC": P(days=[(1, 0.55), (7, 2.00), (15, 3.50), (30, 6.50)]),
    'Falcon Extreme Pc': P(days= [(1, 0.60), (7, 3.00), (30, 5.00)]),

    # ───── IOS ─────
    "VELORA EXTERNAL IOS": P(days=[(1, 0.60), (3, 1.00), (7, 2.00), (15, 3.00)]),
    "Flourite 8BP IOS": P(days=[(1, 2.00), (7, 5.00), (30, 10.00)]),
    "Flourite MLBB IOS": P(days=[(1, 2.00), (7, 5.00), (30, 10.00)]),
    "Cloud CODM IOS": P(days=[(1, 2.00), (7, 4.50), (30, 11.00)]),
    "DELTA PROXY IOS": P(days=[(1, 1.00), (7, 2.00), (30, 4.00)]),
    "MIGUL- INDIA PRO VERSION": P(days=[(1, 2.00), (7, 4.00), (30, 9.00)]),
    "MIGUL- INDIA BASIC": P(days=[(1, 2.00), (7, 4.00), (30, 9.00)]),
    "MIGUL - MONITE BASIC": P(days=[(1, 1.00), (7, 3.00), (30, 5.00)]),
    "MIGUL - MONITE PRO": P(days=[(1, 1.00), (7, 3.00), (30, 5.00)]),
    "SOPHIA CHEAT PROXY IOS": P(days=[(1, 0.70), (7, 2.00), (30, 3.00)]),
    "MIGUL-Vietnam BASIC": P(days=[(1, 1.00), (7, 3.00), (30, 5.00)]),
    "MIGUL- Vietnam PRO": P(days=[(1, 1.00), (7, 3.00), (30, 5.00)]),
    'Vingtage IPA': P(days= [(1, 1.00), (7, 3.00), (30, 6.00)]),
    'Fluorite Magic One': P(days= [(1, 2.00), (7, 4.00), (30, 8.00)]),
       "GBOX ESGIN CERTIFICATE":P(
    days=[(365, 2.00)],
    text=[
        ("0 Month No warranty", 1.85),
        ("1 Yers Month Warenty", 2.00)
    ]
),
    # ───── OTHER ─────
    "GUILD GLORY BOT": P(text=[("1 Basic", 1.10)]),
}

# Android + IOS өнімдері IOS санатында да сол бағамен тұр
PRICES["DRIP WIRE + IOS"] = PRICES["DRIP WIRE ANDROID + IOS"]
PRICES["Phantom + IOS"] = PRICES["Phantom Android + IOS"]
PRICES["ZREX + IOS"] = PRICES["ZREX ANDROID + IOS"]
PRICES["XREG + IOS"] = PRICES["XREG ANDROID+ IOS"]
PRICES["AIM HACK + IOS"] = PRICES["AIM HACK ANDROID + IOS"]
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