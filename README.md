# Autonomous Workspaces

Source code workspaces for the [autonomous_systems](https://github.com/KEMAL-MUDIE/autonomous_systems) monorepo.

Each subdirectory is a ROS2 workspace for a robot type, mounted into its Docker container at `/home/gdr/<type>/workspace/`.

## Structure

```
autonomous_ws/
├── <type>/               ← 26 robot types
│   ├── src/              ← ROS2 packages
│   ├── launch/           ← launch files
│   ├── config/           ← config files
│   ├── scripts/          ← utility scripts
│   └── tests/            ← tests
```

## Active Projects (with real code)

- `gd_drone/` — MAVSDK/MAVROS UAV control
- `gd_swarm/` — Multi-UAV swarm coordination
- `gd_vehicle/` — Autonomous driving (nav2, ackermann)

## Usage

Each type is symlinked from the monorepo and compose-mounted into its container.
