# CARDIA

**Cardiac Activity Recognition through Deterministic Input Automata**

An educational ECG event sequence detector using finite automata. CARDIA reads
heartbeats as N/S/V/F/Q symbols from the MIT-BIH Arrhythmia Database and detects
single PVCs, couplets, runs, bigeminy, and trigeminy.

> **Disclaimer:** This project is for education only. It is not a diagnostic
> tool and does not replace a cardiologist.

**ECG Event Sequence Detector Using Finite Automata, with a Mobile Application**
COSC 302 – Automata and Language Theory
Polytechnic University of the Philippines – Sta. Mesa, A.Y. 2026-2027
BSCS 3-5 · Instructor: Prof. Ria A. Sagum

## How it works

Each heartbeat is mapped to one of five symbols (N, S, V, F, Q). The sequence is
read one beat at a time by three machines:

| Machine | Type | Detects |
|---|---|---|
| M1 | Mealy machine | Single PVC, couplet, run |
| M2 | DFA | Bigeminy (V N V N V) |
| M3 | DFA | Trigeminy (V N N V N N V) |

A sequence of only N beats keeps every machine in its start state and reports no
pattern. The program stops when the input ends, and M1 reports any pending burst
at that point.

## Tech stack

- **Backend:** Python, FastAPI, wfdb
- **Mobile app:** Expo (React Native), TypeScript
- **Diagrams:** JFLAP
- **Evaluation:** Python, matplotlib

## Run the backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0
```

## Run the app

```bash
cd frontend
npm install
npx expo start
```

Set the backend address in `frontend/constants/config.ts`. Use your laptop's
local IP, not `localhost`, and keep the phone and laptop on the same wifi.

## Folders

| Folder | What's inside |
|---|---|
| `backend/` | Python engine, API, data prep, evaluation, tests |
| `frontend/` | Expo mobile app |
| `docs/` | Diagrams, paper drafts, screenshots |
| `shared/` | `formats.md`, the backend and frontend data contract |

## Data

Beat annotations come from the
[MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/) on PhysioNet.
The paced records (102, 104, 107, 217) are excluded, which leaves 44 records.

## Team

**Group 4** · BSCS 3-5

- Brillo, Gabriel Benedict T.
- Mentes, Matthew Sean Cody C.
- Santiago, Rosmel N.
- Zacarias, Diana Loreanne M.