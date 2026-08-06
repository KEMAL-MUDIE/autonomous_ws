# HARNESS.md — project-level harness (autonomous_ws)

This repository is the **source workspace** for the autonomous engineering system and is
governed by the monorepo harness. Read the canonical documents first:

- `/mnt/nvme0/autonomous_systems/HARNESS.md` (monorepo, sibling path)
- `/mnt/nvme0/autonomous_systems/shared/harness/HARNESS.md` (harness infra copy)
- `/mnt/nvme0/autonomous_systems/shared/harness/GITHUB_GOVERNANCE.md` (git/GitHub rules)

## Local Harness Scope

- **Purpose**: ROS2 source workspaces, one directory per robot type. Each workspace is
  symlinked into the monorepo as `modules/<type>/workspace` and compose-mounted into the
  type's container at `/home/gdr/<type>/workspace/`.
- **Workspaces**: 29 directories mirroring `gd_bench/robot_registry.py` keys. Concrete
  containers `gd_drone`, `gd_swarm`, `gd_vehicle` map to the abstract registry types
  `drone`, `swarm`, `vehicle`; the other 26 map 1:1.
- **Structure**: every workspace has `src/`, `launch/`, `config/`, `scripts/`, `tests/`.
- **Active workspaces**: `gd_drone/` (MAVSDK/MAVROS), `gd_swarm/` (multi-UAV swarm),
  `gd_vehicle/` (nav2/ackermann). All others are placeholders awaiting real ROS2 code.
- **Protected**: active workspaces must not be scaffolded-over; the scaffold only
  (re)writes `src/main.py`/`src/__init__.py` placeholders in its target workspace.
- **Security posture**: source code only — no secrets, no credentials, no build secrets.
  Real container privileges are governed in the monorepo (canonical `x-common` anchor).

## Git

- Repository: `KEMAL-MUDIE/autonomous_ws` (`https://github.com/KEMAL-MUDIE/autonomous_ws.git`),
  default branch `main`.
- Branch standard: `<type>/<project>/<task-id>-<short-description>`
  (e.g. `feat/perception/WS-101-add-depth-node`).
- Commit format: `<type>(<scope>): <imperative summary> [<task-id>]` with Why/What/
  Validation/Risks + Task/Agent-Role/Agent-Tool/Harness-Run.
- Use the monorepo git helpers: `shared/harness/scripts/git/create-task-branch.sh` and
  `create-worktree.sh`; run `validate-before-commit.sh` before every commit.
- Never push directly to `main`; integrate via PRs. Approval levels 3+ require human approval.

## Validation Gates

| Gate | Command | When |
|---|---|---|
| Workspace↔registry | every `robot_registry.py` type has a matching workspace dir (and vice-versa) | any scaffold / registry change |
| Python syntax | `python3 -m py_compile $(find . -name "*.py" -not -path "./.git/*")` | any Python change |
| Structure | each workspace has `src/ launch/ config/ scripts/ tests/` | any scaffold change |
| Docker compose | `docker compose -f autonomous_systems/autonomous_<div>/<type>/compose.yml ... config --quiet` | when the monorepo container contract changes |
| Security review | security-reviewer agent PASS | any new code / config |

## Contacts

- Owner: GuideDog-ETRI autonomous systems team (source workspace).
