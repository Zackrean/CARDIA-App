# ECG Sequence Detector

An educational ECG event sequence detector using finite automata. It reads
heartbeats as N/S/V/F/Q symbols from the MIT-BIH Arrhythmia Database and detects
single PVCs, couplets, runs, bigeminy, and trigeminy.

> **Disclaimer:** This project is for education only. It is not a diagnostic
> tool and does not replace a cardiologist.

COSC 302 – Automata and Language Theory, PUP Sta. Mesa, A.Y. 2026-2027

## Machines
- **M1** (Mealy): single PVC, couplet, run
- **M2** (DFA): bigeminy
- **M3** (DFA): trigeminy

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

## Folders
| Folder | What's inside | Owner |
|---|---|---|
| `backend/` | Python engine, API, data prep, evaluation, tests | |
| `frontend/` | Expo mobile app | |
| `docs/` | Diagrams, paper drafts, screenshots | |
| `shared/` | `formats.md`, the backend/frontend data contract | |

## Team
- Brillo, Gabriel Benedict
- Mentes, Matthew Sean Cody
- Santiago, Rosmel
- Zacarias, Diana Loreanne M.