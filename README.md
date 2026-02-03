# CTFS (exercises and scripts)

This repository contains a collection of exercises, challenge statements and scripts used for practicing security techniques (CTFs, exploitation, web, binaries, etc.). 

## Top-level structure

- `2_interactions/` — Network interactions and exploitation (sockets, HTTP requests).
- `3_race_conditions/` — Race condition and concurrency challenges.
- `4_XSS_CSRF/` — XSS, CSRF examples and cookie handling.
- `5_SQL_injection/` — SQL injection examples and exercises.
- `6_BO/` — Buffer overflow and binary exploitation challenges.
- `7_format_str/` — Format string vulnerabilities and related techniques.

Each folder usually contains a `scripts/` subdirectory with tools and PoCs to reproduce the challenges, and when applicable an `base_code/` directory with source code or example servers.

## Prerequisites
- Python 3 (recommended 3.8+)
- Common tools: `gcc`, `gdb`, `pwntools` (optional), `netcat`/`nc`.

To install Python dependencies (if any):

```bash
python3 -m pip install --user -r requirements.txt  # if present
```

## Usage

1. Change into the challenge directory you want to run. Example:

```bash
cd 2_interactions/scripts
python3 guess_a_big_number.py
```

2. Check the `.md` file inside each folder for challenge-specific instructions.

3. For C challenges, compile with `gcc` and run locally or use the example server in `base_code/`.


## Disclaimer

This repository is intended for learning and research. Do not use the materials for malicious activities or without proper authorization.


