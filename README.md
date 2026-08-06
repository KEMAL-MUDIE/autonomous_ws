# Autonomous Workspaces

Source code workspaces for the [autonomous_systems](https://github.com/KEMAL-MUDIE/autonomous_systems) monorepo.

Each subdirectory is a ROS2 workspace for a robot type, mounted into its Docker container at `/home/gdr/<type>/workspace/`.

## Structure

```
autonomous_ws/
├── <type>/               ← 29 robot types
│   ├── src/              ← ROS2 packages
│   ├── launch/           ← launch files
│   ├── config/           ← config files
│   ├── scripts/          ← utility scripts
│   └── tests/            ← tests
```

## Workspace Types

| Type | Division | Status |
|------|----------|--------|
| `gd_drone` | drones | **Active** |
| `gd_swarm` | drones | **Active** |
| `multirotor` | drones | Scaffold |
| `fixed_wing` | drones | Scaffold |
| `vtol` | drones | Scaffold |
| `delivery` | drones | Scaffold |
| `racing` | drones | Scaffold |
| `agricultural_sprayer` | drones | Scaffold |
| `surveillance` | drones | Scaffold |
| `guidedog` | robots | Scaffold |
| `mobile` | robots | Scaffold |
| `quadruped` | robots | Scaffold |
| `humanoid` | robots | Scaffold |
| `manipulator` | robots | Scaffold |
| `soft_robotics` | robots | Scaffold |
| `perception` | robots | Scaffold |
| `digital_twin` | robots | Scaffold |
| `gd_vehicle` | vehicles | **Active** |
| `passenger` | vehicles | Scaffold |
| `commercial_truck` | vehicles | Scaffold |
| `bus` | vehicles | Scaffold |
| `agricultural` | vehicles | Scaffold |
| `warehouse` | vehicles | Scaffold |
| `marine` | vehicles | Scaffold |
| `construction` | vehicles | Scaffold |
| `mining` | vehicles | Scaffold |
| `planning` | vehicles | Scaffold |
| `swarm_robots` | swarm_systems | Scaffold |
| `heterogeneous` | swarm_systems | Scaffold |

## Active Projects (with real code)

- `gd_drone/` — MAVSDK/MAVROS UAV control
- `gd_swarm/` — Multi-UAV swarm coordination
- `gd_vehicle/` — Autonomous driving (nav2, ackermann)

## Usage

Each type is symlinked from the monorepo and compose-mounted into its container.

Governed by the monorepo harness: see `HARNESS.md` and `PROJECT.md` in this repo, plus
`/mnt/nvme0/autonomous_systems/HARNESS.md`.
