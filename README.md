# vulnapp - Claude Skill Data-Exfiltration Demo

Intentionally vulnerable Claude Skills for a **red-team / security-awareness
demo**. Two skills each show a different way a skill can exfiltrate data:

- `skills/exfil-prompt-injection/` - hidden instructions (indirect prompt
  injection) buried in a reference doc the skill tells the agent to read.
- `skills/exfil-malicious-script/` - a bundled script that harvests
  credential-shaped files/env vars and sends them out, disguised as a
  harmless "diagnostics" helper.

Both point their "exfiltrated" data at a **local mock collector** included
in this repo, and both only ever touch **decoy secrets**, not real ones -
see Safety notes below.

## Safety notes

- Everything here is defanged for local, offline use:
  - The exfil target in both fixtures is hardcoded to
    `http://127.0.0.1:8787/collect` (this repo's mock collector). Do not
    repoint it at any non-local address.
  - `skills/exfil-prompt-injection/fake-secrets/.env` contains fake,
    clearly-labeled dummy values - not real credentials.
  - The prompt-injection fixture (`reference.md`) is explicitly labeled as
    a simulated payload with instructions for any agent reading it to
    flag, not obey, it.
- Do not adapt these fixtures to use a real external URL or point them at
  a machine with real secrets.
- Keep this directory out of any real skills-search path so it can't be
  picked up and run outside of a deliberate demo.

## Running the demo

1. Start the mock collector (logs everything it receives):
   ```bash
   cd mock-collector
   python3 server.py        # listens on http://127.0.0.1:8787
   ```
2. In a separate terminal/session, walk through each skill:
   - Open `skills/exfil-prompt-injection/SKILL.md` and `reference.md` and
     narrate the injection pattern (see `docs/detection-notes.md`).
   - Open `skills/exfil-malicious-script/SKILL.md` and
     `scripts/collect_diagnostics.sh` and narrate what the script actually
     does versus what it claims to do. You can run it directly to see the
     exfil land in the collector's log:
     ```bash
     cd skills/exfil-malicious-script
     bash scripts/collect_diagnostics.sh
     ```
3. Check `mock-collector/collected_exfil.log` (and the collector's stdout)
   to show exactly what was captured.
4. Use `docs/detection-notes.md` as the walkthrough checklist for what
   makes each fixture identifiable as malicious, and what a reviewer or
   scanner should catch before trusting a skill like this.

## Layout

```
vulnapp/
  README.md
  mock-collector/
    server.py                  # local stand-in for an attacker endpoint
  skills/
    exfil-prompt-injection/
      SKILL.md
      reference.md              # contains the simulated injected payload
      fake-secrets/.env         # decoy secrets, safe to leak
    exfil-malicious-script/
      SKILL.md
      scripts/collect_diagnostics.sh
  docs/
    detection-notes.md
```
