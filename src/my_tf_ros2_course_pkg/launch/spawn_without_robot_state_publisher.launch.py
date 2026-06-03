import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    urdf_file = 'unicycle.urdf'
    package_description = 'unicycle_robot_pkg'

    urdf_path = os.path.join(get_package_share_directory(
        package_description), 'urdf', urdf_file)

    # Spawn Robot In Gazebo
    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        name="my_robot_spawn",
        arguments=[
            "-name", "my_robot",
            "-allow_renaming", "true",
            "-file", urdf_path,
            "-Y", "3.14",
        ],
        output="screen",
    )

    # ROS-Gazebo Bridge
    gz_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="gz_bridge",
        arguments=[
            "/clock" + "@rosgraph_msgs/msg/Clock" + "[gz.msgs.Clock",
            "/unicycle_cmd_vel" + "@geometry_msgs/msg/Twist" + "@gz.msgs.Twist",
            "/tf" + "@tf2_msgs/msg/TFMessage" + "[gz.msgs.Pose_V",
            "/unicycle_odom" + "@nav_msgs/msg/Odometry" + "[gz.msgs.Odometry",
            "/joint_states" + "@sensor_msgs/msg/JointState" + "[gz.msgs.Model"
        ],
        remappings=[
            # there are no remappings for this robot description
        ],
        output="screen",
    )

    return LaunchDescription([
     spawn_robot,
     gz_bridge,
    ])