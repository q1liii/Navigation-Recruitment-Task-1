#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys, select, termios, tty

# 配置你想要的固定速度
LINEAR_VEL = 0.5  # 前进后退速度 (m/s)
STAFE_VEL = 0.4   # 左右平移速度 (m/s) - 因为是 planar_move，支持平移
ANGULAR_VEL = 1.0 # 旋转速度 (rad/s)

msg = """
---------------------------
控制你的哨兵机器人!
---------------------------
移动方向:
        w
   a    s    d

q/e : 左右平移 (Planar Mode)
space : 强制停止

CTRL-C 退出
---------------------------
"""

class TeleopService(Node):
    def __init__(self):
        super().__init__('sentry_teleop')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.settings = termios.tcgetattr(sys.stdin)

    def get_key(self):
        tty.setraw(sys.stdin.fileno())
        rlist, _, _ = select.select([sys.stdin], [], [], 0.1)
        if rlist:
            key = sys.stdin.read(1)
        else:
            key = ''
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)
        return key

    def run(self):
        try:
            print(msg)
            while True:
                key = self.get_key()
                twist = Twist()

                if key == 'w':
                    twist.linear.x = LINEAR_VEL
                elif key == 's':
                    twist.linear.x = -LINEAR_VEL
                elif key == 'a':
                    twist.angular.z = ANGULAR_VEL
                elif key == 'd':
                    twist.angular.z = -ANGULAR_VEL
                elif key == 'q':
                    twist.linear.y = STAFE_VEL
                elif key == 'e':
                    twist.linear.y = -STAFE_VEL
                elif key == ' ':
                    twist.linear.x = 0.0
                    twist.linear.y = 0.0
                    twist.angular.z = 0.0
                elif key == '\x03': # CTRL-C
                    break
                else:
                    # 如果没有按键按下，保持静止或发送停止指令
                    # 注意：如果你希望按住动，松开停，这里需要处理逻辑
                    pass

                self.publisher_.publish(twist)

        except Exception as e:
            print(e)
        finally:
            self.publisher_.publish(Twist()) # 停止机器人

def main():
    rclpy.init()
    node = TeleopService()
    node.run()
    rclpy.shutdown()

if __name__ == '__main__':
    main()