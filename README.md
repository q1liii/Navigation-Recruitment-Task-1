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


### 2.2 One-command init build (recommended, first time only)
```shell
cd deus_simulation
./scripts/bootstrap_build.sh
source sentry_ws/install/setup.bash
```

> 说明：该脚本仅用于新环境首次初始化。脚本在构建 `livox_ros_driver2` 时会临时删除 `COLCON_IGNORE`，执行 `./build.sh humble` 后自动恢复。

### 2.3 Manual build (if needed)
```shell
# 1) Build & install Livox-SDK2
cd sentry_ws/src/Livox-SDK2
cmake -S . -B build
cmake --build build -j$(nproc)
sudo cmake --install build

# 2) Build Livox ROS Driver 2 (must use this command)
cd ../livox_ros_driver2
source /opt/ros/humble/setup.bash
./build.sh humble

# 3) Build workspace
cd ../../
colcon build
source install/setup.bash
```


## 3. run

### 3.1 single_lidar_control.launch.py
将哨兵导入到蓝方出生地，并且开启rviz点云可视化，键盘控制节点，可以看到哨兵移动过程中伴随的点云地图变化
```shell
ros2 launch deus_simulation single_lidar_control.launch.py
```
