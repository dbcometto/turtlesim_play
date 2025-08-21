# This node commands the turtle to move

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from geometry_msgs.msg import Point
from geometry_msgs.msg import Vector3
from turtlesim.msg import Pose

import numpy as np
from time import perf_counter


class ControlCenter(Node):

    def __init__(self):
        super().__init__('control_center')
        # Initializations
        self.turtleName = "turtle1"

        self.goalPoint = Point()
        self.goalPoint.x = 1.0
        self.goalPoint.y = 1.0

        self.currentPos = Pose()

        self.rotateCommand = 0
        self.errorAccum = 0
        self.errorPast = 0
        self.derivativePast = 0
        self.pastTime = perf_counter()


        # Set up publishing to turtle
        self.publisher_ = self.create_publisher(Twist, self.turtleName + '/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Set up receiving from turtle
        self.subscription = self.create_subscription(Pose,'/'+self.turtleName +'/pose',self.listener_callback,10)


    def listener_callback(self, msg):
        # Update data
        self.currentPos = msg


    def timer_callback(self):

        # Calculate needed angle
        self.currentPos.x = 0.0
        self.currentPos.y = 0.0

        displacement = Vector3()
        displacement.x = self.goalPoint.x - self.currentPos.x
        displacement.y = self.goalPoint.y - self.currentPos.y

        displacementAngle = np.arctan2(displacement.y, displacement.x)

        goalAngle = self.interperetAngle(displacementAngle)
        self.get_logger().info(f'Calculated goal angle of {goalAngle} from currently {self.currentPos.theta}')

        # Simple PI controller
        kp = 0.2
        ki = 0.0005
        kd = 0.0005
        alpha = 0.8

        currentTime = perf_counter()
        dt = currentTime - self.pastTime


        error = self.interperetAngle(goalAngle-self.currentPos.theta)
        self.errorAccum += error
        derivative = alpha*(error-self.errorPast)/dt + (1-alpha)*self.derivativePast


        self.rotateCommand = kp*error + ki*self.errorAccum + kd*derivative

        self.derivativePast = derivative
        self.errorPast = error
        self.pastTime = currentTime

        # Publish command
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = self.rotateCommand
        self.publisher_.publish(msg)

        # Log
        self.get_logger().info(f'Cmd Ang Z: {msg.angular.z}')

    
    def interperetAngle(self, angle):
        while angle > np.pi:
            angle -= 2*np.pi
        while angle < -np.pi:
            angle += 2*np.pi

        return float(angle)


def main(args=None):
    rclpy.init(args=args)

    control_center = ControlCenter()

    rclpy.spin(control_center)

    control_center.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
