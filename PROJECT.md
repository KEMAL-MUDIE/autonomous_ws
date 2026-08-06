# PROJECT.md — autonomous_ws

## Purpose

Source workspace repository for the autonomous engineering system: one ROS2 workspace per
robot type, consumed by the `autonomous_systems` monorepo as `modules/<type>/workspace`
symlinks and compose-mounted at `/home/gdr/<type>/workspace/`.

## Architecture

- Each workspace is `src/` (ROS2 packages), `launch/`, `config/`, `scripts/`, `tests/`.
- 29 workspaces mirror the 29 `gd_bench/robot_registry.py` keys. Concrete containers
  `gd_drone`, `gd_swarm`, `gd_vehicle` map to abstract registry types `drone`, `swarm`,
  `vehicle` (documented design — root HARNESS.md §4 distinguishes robot types vs container
  types). The remaining 26 map 1:1:
  guidedog, mobile, quadruped, humanoid, manipulator, soft_robotics, perception,
  digital_twin, multirotor, fixed_wing, vtol, delivery, racing, agricultural_sprayer,
  surveillance, passenger, commercial_truck, bus, agricultural, warehouse, marine,
  construction, mining, planning, swarm_robots, heterogeneous.
- `src/main.py` / `src/__init__.py` are scaffold placeholders; the monorepo scaffold
  rewrites them with the canonical label format on regeneration.

## Active Workspaces (real code)

- `gd_drone/` — MAVSDK/MAVROS UAV control.
- `gd_swarm/` — Multi-UAV swarm coordination.
- `gd_vehicle/` — Autonomous driving (nav2, ackermann).

All others are placeholders awaiting real ROS2 packages.

## Workflow

```bash
# regenerate a workspace from the monorepo scaffold
/mnt/nvme0/autonomous_systems/shared/templates/scaffold_type.sh <division> <type> "<label>"

# validate
python3 -m py_compile <type>/src/main.py <type>/src/__init__.py
```

## Dependencies

- `autonomous_systems` (sibling repo): harness, registry (`gd_bench/robot_registry.py`),
  scaffold template, Docker/compose contract.
- Global harness: `/mnt/nvme0/autonomous_systems/HARNESS.md`.

## Owners

- GuideDog-ETRI autonomous systems team (source workspace).

## Known Risks & Gotchas

- Workspaces are placeholders until real ROS2 packages land; no simulation/GPU deps here.
- Keep the workspace↔registry mapping aligned; `fleet_status.py --matrix` surfaces drift.
- `gd_drone`/`gd_swarm`/`gd_vehicle` are active — do not scaffold over them.

## Acceptance Tests

- Every `robot_registry.py` type resolves to a workspace dir (and vice-versa), 29 ↔ 29.
- `python3 -m py_compile` passes on all workspace Python files.
- Each workspace has `src/ launch/ config/ scripts/ tests/`.
