# Hogwarts Legacy Voice Mod (`v1.1.0`) — Local Microphone Spellcasting Suite

**Hogwarts-Legacy-Voice-Mod** (`v1.1.0`, aligned with `HogwartsLegacy-SpellCaster`) brings hands-free spoken spellcasting to Hogwarts Legacy via offline **Whisper** and **Moonshine** speech models, direct **UE4SS** shared-memory spell dispatch, optional **Vulkan** GPU inference, and **ViGEm / UEVR** compatibility.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/3293a314-42a8-4af1-b679-733fcf8acf44" />

## Direct UE4SS Spellcasting & Rapid Chaining

- **Zero Keybind Friction**: Drives in-game spell slots directly over UE4SS shared memory instead of fragile keyboard macros, while keeping ViGEm virtual controller and UEVR modes available.
- **100% Local Speech Recognition**: Runs fine-tuned Moonshine or Whisper models locally on CPU or Vulkan GPU with sub-50 ms voice activity detection.
- **Multi-Spell Chaining & Utility Commands**: Speak sequential combos (`Accio` -> `Incendio` -> `Levioso`) plus utility cues (`Revelio`, `Lumos`, `Protego`, `Broom`, `Talents`) with custom pronunciation aliases.
<img width="1333" height="380" alt="image" src="https://github.com/user-attachments/assets/15621cb5-2acd-4b97-96af-ce4283c38f20" />

## Python Spellbook Router CLI

Zero external dependencies — runs directly on **Python 3.10+**:

```bash
python -B -m hl_voice.cli resolve "accio incendio protego"
python -B -m hl_voice.cli profile --engine moonshine --backend vulkan --bridge ue4ss
```
<img width="1300" height="372" alt="image" src="https://github.com/user-attachments/assets/3ae2a9f7-8dfd-4191-b3d5-1fb6d045b467" />
