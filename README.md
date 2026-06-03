# Transformations in ROS2

## Objective

This repository demonstrates how coordinate transformations are handled in ROS2 using the TF2 framework.

The project covers:

- Coordinate Frames
- TF Trees
- Static Transform Broadcaster
- Robot State Publisher
- Transform Visualization
- Gazebo Integration
- Frame Relationships in Robotic Systems

---

## Concepts Covered

### TF2 Framework

TF2 is the coordinate transformation library used in ROS2.

It allows robots to:

- Understand spatial relationships
- Track sensor positions
- Maintain frame hierarchies
- Perform navigation and localization
- Integrate simulation and visualization tools

---

## Validation 1 - Coordinate Frames and TF Tree

Learn how robotic systems are represented using multiple coordinate frames.

Topics Covered:

- Parent and child frames
- Base frame
- Sensor frames
- Frame hierarchy
- TF Tree visualization

Example Frames:

- world
- base_link
- neck_frame
- head_frame

Applications:

- Robot navigation
- Sensor fusion
- Localization
- Motion planning

---

## Validation 2 - Static Transform Broadcaster

Publish a fixed transform between two coordinate frames.

Topics Covered:

- Static transforms
- Parent-child frame relationship
- Translation values
- Rotation values

Example Command:

```bash
ros2 run tf2_ros static_transform_publisher \
1 0 0 0 0 0 world base_link
```

Explanation:

| Parameter | Meaning |
|------------|------------|
| 1 0 0 | X Y Z Translation |
| 0 0 0 | Roll Pitch Yaw |
| world | Parent Frame |
| base_link | Child Frame |

---

## Validation 3 - Robot State Publisher

Robot State Publisher automatically publishes robot transforms from a URDF model.

Topics Covered:

- URDF Integration
- TF Publishing
- Joint State Publishing
- Robot Visualization

Main Launch Command:

```bash
ros2 launch my_robot display.launch.py
```

Verify TF Tree:

```bash
ros2 run tf2_tools view_frames
```

Visualize:

```bash
rviz2
```

---

## Validation 4 - Gazebo Integration with TF

Integrate Gazebo simulation with ROS2 TF infrastructure.

Topics Covered:

- Robot spawning
- TF updates during simulation
- Robot State Publisher
- Gazebo synchronization

Spawn Robot:

```bash
ros2 run gazebo_ros spawn_entity.py \
-file robot.urdf \
-entity my_robot
```

Launch Gazebo:

```bash
ros2 launch my_robot gazebo.launch.py
```

Verify Frames:

```bash
ros2 run tf2_tools view_frames
```

---

## Repository Structure

```text
src/
│
├── tf_examples/
│   ├── launch/
│   ├── urdf/
│   ├── config/
│   ├── scripts/
│   └── package.xml
│
├── static_tf_examples/
│
├── robot_state_publisher_examples/
│
└── gazebo_tf_integration/
```

---

## Key ROS2 Packages Used

- tf2
- tf2_ros
- robot_state_publisher
- joint_state_publisher
- joint_state_publisher_gui
- gazebo_ros
- rviz2

---

## Build Instructions

```bash
cd ~/ros2_ws

colcon build

source install/setup.bash
```

---

## Learning Outcomes

After completing this repository, users will understand:

- How ROS2 represents coordinate systems
- How TF Trees are structured
- How static and dynamic transforms work
- How robot_state_publisher generates transforms
- How Gazebo integrates with TF2
- How RViz visualizes frame relationships

---

## Future Improvements

- Dynamic Transform Broadcaster
- Multi-Robot TF Trees
- Sensor Frame Integration
- Camera and LiDAR Frames
- Navigation Stack Integration