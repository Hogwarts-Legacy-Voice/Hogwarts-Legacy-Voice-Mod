import argparse
import json

from .spellbook import build_asr_profile, resolve_utterance


def main() -> int:
    parser = argparse.ArgumentParser(prog="hl-voice", description="Hogwarts Legacy Voice Mod CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_res = sub.add_parser("resolve", help="Parse spoken spell chain into UE4SS actions")
    p_res.add_argument("utterance", help="Spoken phrase, e.g. 'accio incendio'")

    p_prof = sub.add_parser("profile", help="Emit ASR and dispatch bridge configuration")
    p_prof.add_argument("--engine", choices=["moonshine", "whisper"], default="moonshine")
    p_prof.add_argument("--backend", choices=["cpu", "vulkan"], default="vulkan")
    p_prof.add_argument("--bridge", choices=["ue4ss", "vigem", "uevr"], default="ue4ss")

    args = parser.parse_args()
    if args.cmd == "resolve":
        out = {"utterance": args.utterance, "actions": resolve_utterance(args.utterance)}
    else:
        out = build_asr_profile(args.engine, args.backend, args.bridge)

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
