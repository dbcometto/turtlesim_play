from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'turtlesim_play'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dbcometto',
    maintainer_email='111076949+dbcometto@users.noreply.github.com',
    description='This package tells a turtlesim to drive to different tasks',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'controller = turtlesim_play.control_center:main',
        ],
    },
)
