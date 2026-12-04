import json
from pathlib import Path
import sys
import time
import matplotlib.pyplot as plt

sys.path.append(str(Path(__file__).resolve().parent.parent))
from app.automata import normalize_beats, regex_verify_bursts, run_automata
from app.loader import DATA_DIR


def overlaps(a_start: int, a_end: int, b_start: int, b_end: int) -> bool:
    return max(a_start, b_start) <= min(a_end, b_end)


def main() -> None:
    files = sorted(DATA_DIR.glob("*.json"))
    if not files:
        print("No prepared records found. Run: python data_prep/prepare_mitbih.py")
        return

    sizes = []
    timings_ms = []
    tp, fp, fn = 0, 0, 0
    regex_mismatches = 0

    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        seq_str = data["beats"]
        beats = normalize_beats(seq_str)

        t0 = time.perf_counter()
        res, _ = run_automata(beats, data.get("samples"))
        elapsed_ms = (time.perf_counter() - t0) * 1000

        sizes.append(len(beats))
        timings_ms.append(elapsed_ms)

        # 1. Regex check for M1
        expected_bursts = regex_verify_bursts(seq_str)
        for k in ("SINGLE_PVC", "COUPLET", "RUN"):
            if res.counts[k] != expected_bursts[k]:
                regex_mismatches += 1
                print(f"Mismatch in {data['record']} for {k}: {res.counts[k]} vs {expected_bursts[k]}")

        # 2. Episode overlap evaluation for Bigeminy & Trigeminy
        pred_eps = [d for d in res.detections if d.pattern in {"BIGEMINY", "TRIGEMINY"}]
        gt_eps = data.get("rhythmEpisodes", [])

        matched_gt = set()
        for pred in pred_eps:
            target_code = "(B" if pred.pattern == "BIGEMINY" else "(T"
            hit = False
            for idx, gt in enumerate(gt_eps):
                if gt["rhythm"] == target_code and overlaps(
                    pred.beatNumber, pred.endBeat, gt["startBeat"], gt["endBeat"]
                ):
                    hit = True
                    matched_gt.add(idx)
            if hit:
                tp += 1
            else:
                fp += 1
        fn += len(gt_eps) - len(matched_gt)

    sensitivity = tp / (tp + fn) if (tp + fn) else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0

    print(f"Records evaluated: {len(files)}")
    print(f"Regex mismatches:  {regex_mismatches}")
    print(f"Bigeminy/Trigeminy Sensitivity: {sensitivity:.4f} (TP={tp}, FN={fn})")
    print(f"Bigeminy/Trigeminy Precision:   {precision:.4f} (TP={tp}, FP={fp})")

    plt.figure(figsize=(8, 4.5))
    plt.scatter(sizes, timings_ms, color="#2563eb", alpha=0.8)
    plt.title("CARDIA Runtime vs. Record Length (44 MIT-BIH Records)")
    plt.xlabel("Number of Beats")
    plt.ylabel("Execution Time (ms)")
    plt.grid(True, linestyle="--", alpha=0.4)
    out_plot = Path(__file__).resolve().parent / "runtime_plot.png"
    plt.tight_layout()
    plt.savefig(out_plot, dpi=150)
    print(f"Saved runtime chart to {out_plot}")


if __name__ == "__main__":
    main()