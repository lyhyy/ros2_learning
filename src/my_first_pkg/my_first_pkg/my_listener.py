#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MyListener(Node):
    """一个订阅 my_chatter、把收到的内容打印出来的节点。"""

    def __init__(self):
        super().__init__('my_listener')

        # 创建订阅者：
        #   消息类型 = String（必须和发布者一致）
        #   话题名   = my_chatter（必须和发布者一致）
        #   回调函数 = self.callback（收到消息就调它）
        #   队列长度 = 10
        # 注意：必须用 self.subscription 保存引用，否则会被垃圾回收！
        self.subscription = self.create_subscription(
            String,
            'my_chatter',
            self.callback,
            10,
        )

        self.get_logger().info('my_listener 已启动，等待消息...')

    def callback(self, msg):
        """每收到一条消息，rclpy 就自动调用这个函数。"""
        self.get_logger().info(f'收到: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = MyListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
