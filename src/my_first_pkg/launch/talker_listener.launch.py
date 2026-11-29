from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package = 'my_first_pkg',
            executable = 'my_talker',
            name = 'my_talker',
            output = 'screen',
            parameters = [{
                'message': '来自launch的消息',
                'period': 2.0,
            }],
        ),
        Node(
            package = 'my_first_pkg',
            executable = 'my_listener',
            name = 'my_listener',
            output = 'screen',
        ),
    ])