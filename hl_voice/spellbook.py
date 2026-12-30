import re

SPELLS = {
    "incendio": ("Damage", "Incendio"),
    "confringo": ("Damage", "Confringo"),
    "expelliarmus": ("Damage", "Expelliarmus"),
    "diffindo": ("Damage", "Diffindo"),
    "bombarda": ("Damage", "Bombarda"),
    "accio": ("Force", "Accio"),
    "depulso": ("Force", "Depulso"),
    "descendo": ("Force", "Descendo"),
    "flipendo": ("Force", "Flipendo"),
    "levioso": ("Control", "Levioso"),
    "glacius": ("Control", "Glacius"),
    "revelio": ("Essential", "Revelio"),
    "lumos": ("Essential", "Lumos"),
    "protego": ("Defense", "Protego"),
    "reparo": ("Essential", "Reparo"),
    "broom": ("Mount", "Broomstick"),
}

ALIASES = {
    "akio": "accio",
    "axio": "accio",
    "lumus": "lumos",
    "revelyo": "revelio",
    "protago": "protego",
}


def resolve_utterance(text: str) -> list[dict]:
    tokens = re.findall(r"[a-z]+", text.lower())
    actions = []
    for tok in tokens:
        canonical = ALIASES.get(tok, tok)
        if canonical in SPELLS:
            cat, name = SPELLS[canonical]
            actions.append({"spoken": tok, "category": cat, "spell": name})
    return actions


def build_asr_profile(engine: str = "moonshine", backend: str = "vulkan", bridge: str = "ue4ss") -> dict:
    return {
        "mod": "Hogwarts-Legacy-Voice-Mod",
        "version": "1.1.0",
        "asrEngine": engine if engine in ("moonshine", "whisper") else "moonshine",
        "computeBackend": backend if backend in ("cpu", "vulkan") else "cpu",
        "dispatchBridge": bridge if bridge in ("ue4ss", "vigem", "uevr") else "ue4ss",
        "vadThresholdDb": -32,
        "offlineOnly": True,
    }
