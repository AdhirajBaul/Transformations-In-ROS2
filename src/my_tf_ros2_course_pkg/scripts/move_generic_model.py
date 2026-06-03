#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from tf2_ros import Buffer, TransformListener
from ros_gz_interfaces.srv import SetEntityPose

def quat_mult(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (
        aw*bx + ax*bw + ay*bz - az*by,
        aw*by - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by - az*bz,
    )

def rotate_vec(v, q):
    # v' = q * (v,0) * q_conj
    x, y, z = v
    qx, qy, qz, qw = q
    qc = (-qx, -qy, -qz, qw)
    vq = (x, y, z, 0.0)
    t = quat_mult(q, vq)
    r = quat_mult(t, qc)
    return (r[0], r[1], r[2])

class CamBotFollower(Node):
    def __init__(self):
        super().__init__("cam_bot_follower")

        # Parameters
        self.declare_parameter("world", "default")
        self.declare_parameter("model_name", "cam_bot")
        self.declare_parameter("fixed_frame", "odom")          # TF parent frame
        self.declare_parameter("target_frame", "my_front_turtle_frame")
        self.declare_parameter("offset_xyz", [0.0, 0.0, 0.0])  # offset in target frame
        self.declare_parameter("rate_hz", 30.0)

        self.world = self.get_parameter("world").value
        self.model_name = self.get_parameter("model_name").value
        self.fixed_frame = self.get_parameter("fixed_frame").value
        self.target_frame = self.get_parameter("target_frame").value
        self.offset_xyz = self.get_parameter("offset_xyz").value
        rate_hz = float(self.get_parameter("rate_hz").value)

        # TF
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Service client
        srv = f"/world/{self.world}/set_pose"
        self.cli = self.create_client(SetEntityPose, srv)
        self.get_logger().info(f"Waiting for service {srv} ...")
        self.cli.wait_for_service()

        # Entity type enum: read your constant if you want; 2 commonly corresponds to MODEL
        self.ENTITY_MODEL = 2

        self.timer = self.create_timer(1.0 / rate_hz, self.tick)

    def tick(self):
        try:
            tf = self.tf_buffer.lookup_transform(
                self.fixed_frame,
                self.target_frame,
                rclpy.time.Time()
            )
        except Exception as e:
            self.get_logger().warn(f"TF lookup failed: {e}")
            return

        tx = tf.transform.translation.x
        ty = tf.transform.translation.y
        tz = tf.transform.translation.z
        qx = tf.transform.rotation.x
        qy = tf.transform.rotation.y
        qz = tf.transform.rotation.z
        qw = tf.transform.rotation.w
        q = (qx, qy, qz, qw)

        # Offset defined in target frame so it stays "above" even when robot turns
        ox, oy, oz = self.offset_xyz
        rox, roy, roz = rotate_vec((ox, oy, oz), q)

        req = SetEntityPose.Request()
        req.entity.name = self.model_name
        req.entity.type = self.ENTITY_MODEL  # MODEL enum

        req.pose.position.x = tx + rox
        req.pose.position.y = ty + roy
        req.pose.position.z = tz + roz
        req.pose.orientation.x = qx
        req.pose.orientation.y = qy
        req.pose.orientation.z = qz
        req.pose.orientation.w = qw

        self.cli.call_async(req)

def main():
    rclpy.init()
    node = CamBotFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()