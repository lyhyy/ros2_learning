#!/usr/bin/env python3
import rclpy                      # ROS 2 的 Python 客户端库
from rclpy.node import Node       # 所有节点的基类
from std_msgs.msg import String   # 消息类型：字符串


class MyTalker(Node):
    """一个每秒发布一条字符串的节点。"""

    def __init__(self):
        # 给节点起名字，这个名字会出现在 ros2 node list 里
        super().__init__('my_talker')

        self.declare_parameter('message','你好 ROS 2')
        self.declare_parameter('period',1.0)

        period = self.get_parameter('period').value

        # 创建发布者：消息类型=String，话题名=my_chatter，队列长度=10
        self.publisher_ = self.create_publisher(String, 'my_chatter', 10)

        # 创建定时器：每 1.0 秒调用一次 timer_callback
        self.timer = self.create_timer(period, self.timer_callback)

        self.count = 0
        self.get_logger().info('my_talker 节点已启动')

    def timer_callback(self):
        msg = String()
        text = self.get_parameter('message').value
        msg.data = f'{text},这是第 {self.count} 条消息'
        self.publisher_.publish(msg)
        self.get_logger().info(f'发布: {msg.data}')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)      # 初始化 ROS 2
    node = MyTalker()
    try:
        rclpy.spin(node)       # 让节点持续运行，等待并处理回调
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
