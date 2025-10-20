import os
from launch import LaunchDescription
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # 定位到功能包的地址
    pkg_share = FindPackageShare(package='cartographer_learn').find('cartographer_learn')

    use_sim_time = LaunchConfiguration('use_sim_time', default='false')

    configuration_directory = LaunchConfiguration('configuration_directory',default= os.path.join(pkg_share, 'config') )

    configuration_basename = LaunchConfiguration('configuration_basename', default='learn_3d.lua')
    rviz_config_dir = os.path.join(pkg_share, 'config')+"/demo_3d.rviz"

    resolution = LaunchConfiguration('resolution',default='0.05')

    publish_period_sec = LaunchConfiguration('publish_period_sec',default='1.0')
    print(f"rviz config in {rviz_config_dir}")


        #=====================声明三个节点，cartographer/occupancy_grid_node/rviz_node=================================
    cartographer_node = Node(
        package='cartographer_ros',
        executable='cartographer_node',
        name='cartographer_node',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}],
        arguments=['-configuration_directory', configuration_directory,
                   '-configuration_basename', 'learn_3d.lua'],
        remappings=[
            ('points2' , '/scan_3d'),
            ('imu' , '/imu')
        ]
        )
    
    cartographer_occupancy_grid_node = Node(
        package='cartographer_ros',
        executable='cartographer_occupancy_grid_node',
        name='cartographer_occupancy_grid_node' ,
        output='screen' ,
        parameters=[{'use_sim_time': use_sim_time}] ,
        arguments=['-resolution', resolution , '-publish_period_sec' , publish_period_sec]
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d',rviz_config_dir],
        parameters=[{'use_sim_time':use_sim_time}],
        output='screen'
    )         
    ld = LaunchDescription()
    ld.add_action(cartographer_node)
    ld.add_action(rviz_node)
    ld.add_action(cartographer_occupancy_grid_node)
    return ld
        
