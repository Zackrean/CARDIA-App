import json
from pathlib import Path
import sys
import wfdb

sys.path.append(str(Path(__file__).resolve().parent.parent))
from app.loader import DATA_DIR, MITBIH_RECORDS

# Table 2: AAMI EC57 Beat Symbol Mapping
BEAT_MAP = {
    "N": "N", "L": "N", "R": "N", "e": "N", "j": "N",
    "A": "S", "a": "S", "J": "S", "S": "S",
    "V": "V", "E": "V",
    "F": "F",
    "/": "Q", "f": "Q", "Q": "Q",
}


def prepare_all() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for rec_id in MITBIH_RECORDS:
        print(f"Preparing MIT-BIH record {rec_id}...")
        ann = wfdb.rdann(rec_id, "atr", pn_dir="mitdb")

        beats = []
        samples = []
        rhythm_episodes = []
        active_rhythm = None
        rhythm_start_beat = 1

        for sym, sample, aux in zip(ann.symbol, ann.sample, ann.aux_note):
            note = aux.strip() if aux else ""
            if note.startswith("("):
                if active_rhythm in {"(B", "(T"}:
                    rhythm_episodes.append({
                        "rhythm": active_rhythm,
                        "startBeat": rhythm_start_beat,
                        "endBeat": max(rhythm_start_beat, len(beats)),
                    })
                active_rhythm = note
                rhythm_start_beat = len(beats) + 1

            mapped = BEAT_MAP.get(sym)
            if mapped is not None:
                beats.append(mapped)
                samples.append(int(sample))

        if active_rhythm in {"(B", "(T"} and len(beats) >= rhythm_start_beat:
            rhythm_episodes.append({
                "rhythm": active_rhythm,
                "startBeat": rhythm_start_beat,
                "endBeat": len(beats),
            })

        out = {
            "record": rec_id,
            "fs": 360,
            "beatCount": len(beats),
            "beats": "".join(beats),
            "samples": samples,
            "rhythmEpisodes": rhythm_episodes,
        }
        (DATA_DIR / f"{rec_id}.json").write_text(json.dumps(out), encoding="utf-8")

    print("Done! Prepared all 44 records in backend/data/.")


if __name__ == "__main__":
    prepare_all()