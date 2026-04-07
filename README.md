# 哨兵导航仿真

本项目目的是记录我ros和导航的学习过程，以及用于后续导航算法的测试

## 1. Preparation

### 1.1 OS requirements

  * Ubuntu 22.04 for ROS2 Humble;


### 1.2 Install ROS2
鱼香肉丝一键安装ros环境
```shell
https://fishros.org.cn/forum/topic/20/
```




## 2. Build

### 2.1 Clone 

```shell
git clone https://github.com/ZJUT-Deus/deus_simulation.git
```


### 2.2 Build & install the Livox-SDK2

```shell
cd workspace/src/Livox-SDK2
mkdir build
cd build
cmake .. && make -j
sudo make install
```


### 2.3 Build the Livox ROS Driver 2:
```shell
cd workspace/src/livox_ros_driver2
source /opt/ros/humble/setup.sh
./build.sh humble
```

### 2.4 Build deus_navigation_simulation
```shell
cd workspace
colcon build & source install/setup.bash
```


## 3. run

### 3.1 single_lidar_control.launch.py
将哨兵导入到蓝方出生地，并且开启rviz点云可视化，键盘控制节点，可以看到哨兵移动过程中伴随的点云地图变化
```shell
ros2 launch deus_simulation single_lidar_control.launch.py
```