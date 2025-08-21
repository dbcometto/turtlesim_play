from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim',
            output='screen',
            emulate_tty=True,
            parameters=[
            ]
        ),

        Node(
            package='turtlesim_play',
            executable='controller',
            name='Jim',
            output='screen',
            emulate_tty=True,
            parameters=[
            ]
        )
    ])