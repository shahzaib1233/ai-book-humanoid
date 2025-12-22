---
sidebar_position: 3
---

# Chapter 12: Capstone Project - The Autonomous Humanoid

## Overview

This capstone chapter integrates all concepts learned throughout the textbook into a comprehensive Autonomous Humanoid project. The robot will receive voice commands, plan paths through environments, identify objects using computer vision, and manipulate them appropriately.

## Learning Objectives

By the end of this chapter, you will:
- Integrate all four modules into a cohesive humanoid robot system
- Implement a complete voice-to-action pipeline with navigation and manipulation
- Apply perception, planning, and control techniques in a unified system
- Demonstrate advanced humanoid capabilities through practical examples

## 1. Autonomous Humanoid System Architecture

### Integrated System Overview:
The Autonomous Humanoid combines all learned technologies into a unified system:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        Autonomous Humanoid System                        │
├─────────────────────────────────────────────────────────────────────────┤
│  Voice Command → Speech Recognition → Language Understanding → Action   │
│      Input         (Whisper)           (LLM Planning)           Planning │
│                                                                         │
│  Environment → Perception System → State Estimation → Path Planning    │
│  Sensing        (Vision, LiDAR)      (Localization)    (Nav2)         │
│                                                                         │
│  Task Planning → Motion Planning → Control Execution → Physical Action │
│  (High-level)    (Low-level)        (Real-time)        (Robot)        │
└─────────────────────────────────────────────────────────────────────────┘
```

### Core Subsystems:
1. **Voice Interface**: Natural language command processing
2. **Perception System**: Environment understanding and object detection
3. **Planning Engine**: Task and motion planning
4. **Control System**: Real-time robot control
5. **Safety Manager**: Safety monitoring and emergency responses

## 2. System Integration Architecture

### Main Control Node:
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import PoseStamped, Twist
from sensor_msgs.msg import Image, LaserScan
from nav_msgs.msg import Odometry
import json
import threading
import time
from typing import Dict, List, Optional

class AutonomousHumanoidNode(Node):
    def __init__(self):
        super().__init__('autonomous_humanoid')

        # Initialize subsystems
        self.voice_interface = self.initialize_voice_system()
        self.perception_system = self.initialize_perception_system()
        self.planning_engine = self.initialize_planning_system()
        self.control_system = self.initialize_control_system()
        self.safety_manager = self.initialize_safety_system()

        # Publishers and subscribers
        self.voice_cmd_sub = self.create_subscription(
            String, 'voice_command', self.voice_command_callback, 10
        )
        self.odom_sub = self.create_subscription(
            Odometry, 'odom', self.odom_callback, 10
        )
        self.scan_sub = self.create_subscription(
            LaserScan, 'scan', self.scan_callback, 10
        )
        self.camera_sub = self.create_subscription(
            Image, 'camera/image_raw', self.camera_callback, 10
        )

        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.status_pub = self.create_publisher(String, 'system_status', 10)

        # System state
        self.current_pose = None
        self.is_executing = False
        self.execution_thread = None

        # Initialize system
        self.system_ready = True
        self.get_logger().info('Autonomous Humanoid system initialized')

    def initialize_voice_system(self):
        """Initialize voice command processing system"""
        # This would integrate Whisper and LLM planning
        return VoiceCommandProcessor(
            whisper_api_key=self.get_parameter('whisper_api_key', ''),
            llm_api_key=self.get_parameter('llm_api_key', '')
        )

    def initialize_perception_system(self):
        """Initialize perception and environment understanding"""
        return PerceptionSystem(
            robot_height=self.get_parameter('robot_height', 1.0),
            detection_threshold=self.get_parameter('detection_threshold', 0.5)
        )

    def initialize_planning_system(self):
        """Initialize task and motion planning"""
        return PlanningSystem(
            map_resolution=self.get_parameter('map_resolution', 0.05),
            planning_frequency=self.get_parameter('planning_frequency', 10.0)
        )

    def initialize_control_system(self):
        """Initialize robot control system"""
        return ControlSystem(
            control_frequency=self.get_parameter('control_frequency', 50.0),
            max_velocity=self.get_parameter('max_velocity', 0.5)
        )

    def initialize_safety_system(self):
        """Initialize safety monitoring"""
        return SafetyManager(
            collision_threshold=self.get_parameter('collision_threshold', 0.5),
            stability_margin=self.get_parameter('stability_margin', 0.1)
        )

    def voice_command_callback(self, msg):
        """Process incoming voice commands"""
        if self.is_executing:
            self.get_logger().warn('System busy, ignoring command')
            return

        try:
            # Process voice command and generate action plan
            command_text = msg.data
            self.get_logger().info(f'Received voice command: {command_text}')

            # Update environment state
            env_state = self.get_current_environment_state()

            # Generate action plan
            action_plan = self.planning_engine.plan_from_command(
                command_text, env_state
            )

            if action_plan:
                # Execute plan in separate thread
                self.execution_thread = threading.Thread(
                    target=self.execute_action_plan,
                    args=(action_plan,)
                )
                self.execution_thread.start()
            else:
                self.get_logger().error('Failed to generate action plan')

        except Exception as e:
            self.get_logger().error(f'Error processing voice command: {str(e)}')

    def get_current_environment_state(self) -> Dict:
        """Get current state of environment and robot"""
        return {
            'robot_pose': self.current_pose,
            'detected_objects': self.perception_system.get_detected_objects(),
            'obstacle_map': self.perception_system.get_obstacle_map(),
            'known_locations': self.planning_engine.get_known_locations()
        }

    def execute_action_plan(self, action_plan: List[Dict]):
        """Execute the generated action plan"""
        self.is_executing = True
        self.get_logger().info('Starting action plan execution')

        try:
            for i, action in enumerate(action_plan):
                if not self.safety_manager.is_safe_to_proceed():
                    self.get_logger().error('Safety violation, stopping execution')
                    break

                self.get_logger().info(f'Executing action {i+1}/{len(action_plan)}: {action["type"]}')

                success = self.execute_single_action(action)
                if not success:
                    self.get_logger().error(f'Action {i+1} failed, stopping execution')
                    break

                # Check for interruptions or new commands
                if not self.is_executing:
                    break

        except Exception as e:
            self.get_logger().error(f'Error during plan execution: {str(e)}')

        finally:
            self.is_executing = False
            self.get_logger().info('Action plan execution completed')

    def execute_single_action(self, action: Dict) -> bool:
        """Execute a single action from the plan"""
        action_type = action.get('type', '')

        if action_type == 'navigate':
            return self.execute_navigation_action(action)
        elif action_type == 'manipulate':
            return self.execute_manipulation_action(action)
        elif action_type == 'perceive':
            return self.execute_perception_action(action)
        elif action_type == 'communicate':
            return self.execute_communication_action(action)
        else:
            self.get_logger().error(f'Unknown action type: {action_type}')
            return False

    def execute_navigation_action(self, action: Dict) -> bool:
        """Execute navigation action"""
        target_pose = action.get('target_pose', {})

        # Plan path to target
        path = self.planning_engine.plan_path_to_pose(target_pose)
        if not path:
            return False

        # Follow path with obstacle avoidance
        return self.control_system.follow_path(path)

    def execute_manipulation_action(self, action: Dict) -> bool:
        """Execute manipulation action"""
        object_id = action.get('object_id', '')
        target_location = action.get('target_location', {})

        # Find object in environment
        object_pose = self.perception_system.find_object(object_id)
        if not object_pose:
            self.get_logger().error(f'Object {object_id} not found')
            return False

        # Plan manipulation trajectory
        manipulation_plan = self.planning_engine.plan_manipulation(
            object_pose, target_location
        )

        # Execute manipulation
        return self.control_system.execute_manipulation(manipulation_plan)

    def execute_perception_action(self, action: Dict) -> bool:
        """Execute perception action"""
        target = action.get('target', '')

        # Perform perception task
        perception_result = self.perception_system.perceive_target(target)

        # Update planning system with new information
        self.planning_engine.update_environment(perception_result)

        return True

    def execute_communication_action(self, action: Dict) -> bool:
        """Execute communication action"""
        message = action.get('message', '')

        # This would interface with text-to-speech system
        self.get_logger().info(f'Speaking: {message}')

        # In a real system, this would trigger speech synthesis
        return True

    def odom_callback(self, msg):
        """Update robot pose from odometry"""
        self.current_pose = {
            'x': msg.pose.pose.position.x,
            'y': msg.pose.pose.position.y,
            'theta': self.quaternion_to_yaw(msg.pose.pose.orientation)
        }

    def scan_callback(self, msg):
        """Process laser scan data"""
        # Update perception system with scan data
        self.perception_system.update_scan_data(msg)

    def camera_callback(self, msg):
        """Process camera image"""
        # Update perception system with image data
        self.perception_system.update_image_data(msg)

    def quaternion_to_yaw(self, orientation):
        """Convert quaternion to yaw angle"""
        import math
        siny_cosp = 2 * (orientation.w * orientation.z + orientation.x * orientation.y)
        cosy_cosp = 1 - 2 * (orientation.y * orientation.y + orientation.z * orientation.z)
        return math.atan2(siny_cosp, cosy_cosp)

    def get_parameter(self, name: str, default_value):
        """Get parameter with default fallback"""
        # This would interface with ROS 2 parameter system
        return default_value
```

## 3. Voice Command Processing Integration

### Voice Command Handler:
```python
class VoiceCommandProcessor:
    def __init__(self, whisper_api_key: str, llm_api_key: str):
        self.whisper_client = self.initialize_whisper(whisper_api_key)
        self.llm_client = self.initialize_llm(llm_api_key)
        self.command_history = []

    def initialize_whisper(self, api_key: str):
        """Initialize Whisper client"""
        import openai
        return openai.OpenAI(api_key=api_key)

    def initialize_llm(self, api_key: str):
        """Initialize LLM client"""
        import openai
        return openai.OpenAI(api_key=api_key)

    def process_audio_command(self, audio_data: bytes) -> Dict:
        """Process audio command and return structured action plan"""
        # Transcribe audio using Whisper
        transcript = self.transcribe_audio(audio_data)

        # Generate action plan using LLM
        action_plan = self.generate_action_plan(transcript)

        # Store in history
        self.command_history.append({
            'transcript': transcript,
            'action_plan': action_plan,
            'timestamp': time.time()
        })

        return action_plan

    def transcribe_audio(self, audio_data: bytes) -> str:
        """Transcribe audio using Whisper"""
        import tempfile
        import os
        from scipy.io.wavfile import write

        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
            # Write audio data to temporary file
            # (Assuming audio_data is in appropriate format)
            write(temp_file.name, 16000, audio_data)

            try:
                with open(temp_file.name, 'rb') as audio_file:
                    transcript = self.whisper_client.audio.transcriptions.create(
                        model="whisper-1",
                        file=audio_file
                    )
                return transcript.text
            finally:
                os.unlink(temp_file.name)

    def generate_action_plan(self, command: str) -> List[Dict]:
        """Generate action plan from natural language command"""
        system_prompt = """
        You are a robotic command interpreter. Convert natural language commands
        into structured action plans for a humanoid robot.

        Actions available:
        - navigate: Move robot to a location
        - manipulate: Pick/place objects
        - perceive: Look for objects
        - communicate: Speak to humans

        Environment context is provided separately.

        Return JSON array of actions.
        """

        response = self.llm_client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Command: {command}"}
            ],
            response_format={"type": "json_object"}
        )

        return json.loads(response.choices[0].message.content)
```

## 4. Perception System Integration

### Unified Perception System:
```python
import cv2
import numpy as np
from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import Point
import torch

class PerceptionSystem:
    def __init__(self, robot_height: float = 1.0, detection_threshold: float = 0.5):
        self.robot_height = robot_height
        self.detection_threshold = detection_threshold

        # Initialize perception models
        self.object_detector = self.initialize_object_detector()
        self.depth_estimator = self.initialize_depth_estimator()
        self.lidar_processor = self.initialize_lidar_processor()

        # State variables
        self.current_image = None
        self.current_scan = None
        self.detected_objects = []
        self.obstacle_map = None

    def initialize_object_detector(self):
        """Initialize object detection model (e.g., YOLO, DETR)"""
        # This would load a pre-trained object detection model
        # For example, using torch.hub.load('ultralytics/yolov5', 'yolov5s')
        pass

    def initialize_depth_estimator(self):
        """Initialize depth estimation model"""
        # This would load a depth estimation model
        pass

    def initialize_lidar_processor(self):
        """Initialize LiDAR processing"""
        # This would set up LiDAR processing algorithms
        pass

    def update_image_data(self, image_msg: Image):
        """Process new camera image"""
        # Convert ROS image to OpenCV format
        cv_image = self.ros_image_to_cv2(image_msg)

        # Run object detection
        detections = self.run_object_detection(cv_image)

        # Update internal state
        self.current_image = cv_image
        self.detected_objects = detections

    def update_scan_data(self, scan_msg: LaserScan):
        """Process new laser scan data"""
        # Process LiDAR data for obstacle detection
        obstacle_map = self.process_lidar_scan(scan_msg)

        # Update internal state
        self.current_scan = scan_msg
        self.obstacle_map = obstacle_map

    def run_object_detection(self, image: np.ndarray) -> List[Dict]:
        """Run object detection on image"""
        # This would run the object detection model
        # Return list of detected objects with bounding boxes and confidence
        pass

    def process_lidar_scan(self, scan_msg: LaserScan) -> np.ndarray:
        """Process LiDAR scan for obstacle mapping"""
        # Convert scan ranges to occupancy grid
        ranges = np.array(scan_msg.ranges)
        angles = np.linspace(
            scan_msg.angle_min, scan_msg.angle_max, len(ranges)
        )

        # Filter out invalid ranges
        valid_mask = (ranges > scan_msg.range_min) & (ranges < scan_msg.range_max)

        # Create obstacle map
        obstacle_map = self.create_obstacle_map(ranges[valid_mask], angles[valid_mask])

        return obstacle_map

    def find_object(self, object_name: str) -> Optional[Dict]:
        """Find a specific object in the environment"""
        for obj in self.detected_objects:
            if obj['name'] == object_name and obj['confidence'] > self.detection_threshold:
                return obj

        # If not found in current view, return None
        # In a real system, this might trigger active search
        return None

    def get_detected_objects(self) -> List[Dict]:
        """Get list of currently detected objects"""
        return self.detected_objects

    def get_obstacle_map(self) -> np.ndarray:
        """Get current obstacle map"""
        return self.obstacle_map

    def ros_image_to_cv2(self, image_msg: Image) -> np.ndarray:
        """Convert ROS Image message to OpenCV image"""
        # This would handle the conversion based on encoding
        pass

    def create_obstacle_map(self, ranges: np.ndarray, angles: np.ndarray) -> np.ndarray:
        """Create obstacle map from LiDAR data"""
        # Create occupancy grid
        map_size = 20  # meters
        resolution = 0.1  # meters per cell
        map_width = int(map_size / resolution)

        obstacle_map = np.zeros((map_width, map_width), dtype=np.uint8)

        # Convert ranges and angles to map coordinates
        for r, theta in zip(ranges, angles):
            x = int((r * np.cos(theta)) / resolution + map_width // 2)
            y = int((r * np.sin(theta)) / resolution + map_width // 2)

            if 0 <= x < map_width and 0 <= y < map_width:
                obstacle_map[y, x] = 255  # Mark as obstacle

        return obstacle_map
```

## 5. Planning System Integration

### Advanced Planning System:
```python
from nav_msgs.msg import Path
from geometry_msgs.msg import Pose, PoseStamped
import numpy as np

class PlanningSystem:
    def __init__(self, map_resolution: float = 0.05, planning_frequency: float = 10.0):
        self.map_resolution = map_resolution
        self.planning_frequency = planning_frequency

        # Initialize planners
        self.global_planner = self.initialize_global_planner()
        self.local_planner = self.initialize_local_planner()
        self.manipulation_planner = self.initialize_manipulation_planner()

        # Known locations database
        self.known_locations = {
            'kitchen_counter': {'x': 2.0, 'y': 1.5, 'description': 'Kitchen counter area'},
            'dining_table': {'x': 3.0, 'y': 2.0, 'description': 'Dining table'},
            'couch': {'x': 1.0, 'y': 3.0, 'description': 'Living room couch'},
            'bed': {'x': 4.0, 'y': 4.0, 'description': 'Bedroom bed'}
        }

    def initialize_global_planner(self):
        """Initialize global path planner (e.g., Nav2)"""
        # This would interface with Nav2 or similar
        pass

    def initialize_local_planner(self):
        """Initialize local obstacle avoidance planner"""
        # This would interface with Nav2 local planner
        pass

    def initialize_manipulation_planner(self):
        """Initialize manipulation trajectory planner"""
        # This would handle arm trajectory planning
        pass

    def plan_from_command(self, command: str, environment_state: Dict) -> List[Dict]:
        """Plan action sequence from natural language command"""
        # This would use LLM to interpret command and generate plan
        # For now, we'll implement a rule-based approach

        if 'bring me' in command.lower() or 'pick up' in command.lower():
            return self.plan_retrieve_object(command, environment_state)
        elif 'go to' in command.lower() or 'move to' in command.lower():
            return self.plan_navigation(command, environment_state)
        elif 'clean' in command.lower() or 'organize' in command.lower():
            return self.plan_cleanup_task(command, environment_state)
        else:
            # Default to navigation plan
            return self.plan_generic_navigation(command, environment_state)

    def plan_retrieve_object(self, command: str, env_state: Dict) -> List[Dict]:
        """Plan for retrieving an object"""
        # Extract object name from command
        object_name = self.extract_object_name(command)

        # Find object in environment
        object_pose = self.find_object_pose(object_name, env_state)

        if not object_pose:
            # Object not found, plan to search
            search_plan = [
                {
                    'type': 'communicate',
                    'message': f"I couldn't find the {object_name}. Where should I look?",
                    'target': 'human'
                }
            ]
            return search_plan

        # Plan navigation to object
        navigate_action = {
            'type': 'navigate',
            'target_pose': self.calculate_approach_pose(object_pose),
            'description': f'Navigate to {object_name}'
        }

        # Plan manipulation to pick up object
        pick_action = {
            'type': 'manipulate',
            'action': 'pick',
            'object_id': object_name,
            'object_pose': object_pose,
            'description': f'Pick up {object_name}'
        }

        # If command includes delivery location, add navigation and placement
        delivery_location = self.extract_delivery_location(command)
        if delivery_location:
            # Navigate to delivery location
            delivery_pose = self.get_known_location_pose(delivery_location)
            if delivery_pose:
                navigate_delivery = {
                    'type': 'navigate',
                    'target_pose': delivery_pose,
                    'description': f'Navigate to {delivery_location}'
                }

                # Place object
                place_action = {
                    'type': 'manipulate',
                    'action': 'place',
                    'target_location': delivery_location,
                    'description': f'Place {object_name} at {delivery_location}'
                }

                return [navigate_action, pick_action, navigate_delivery, place_action]

        return [navigate_action, pick_action]

    def plan_navigation(self, command: str, env_state: Dict) -> List[Dict]:
        """Plan for navigation commands"""
        target_location = self.extract_location_name(command)

        if target_location in self.known_locations:
            target_pose = self.known_locations[target_location]
        else:
            # Try to infer location from environment
            target_pose = self.infer_location_pose(command, env_state)
            if not target_pose:
                return [{
                    'type': 'communicate',
                    'message': f"I don't know where '{target_location}' is. Can you show me?",
                    'target': 'human'
                }]

        return [{
            'type': 'navigate',
            'target_pose': target_pose,
            'description': f'Navigate to {target_location}'
        }]

    def plan_cleanup_task(self, command: str, env_state: Dict) -> List[Dict]:
        """Plan for cleanup/organization tasks"""
        # This would implement a more complex multi-object manipulation plan
        cleanup_plan = []

        # Identify objects that need to be moved
        objects_to_move = self.identify_objects_for_cleanup(env_state)

        for obj in objects_to_move:
            # Navigate to object
            navigate_to_obj = {
                'type': 'navigate',
                'target_pose': self.calculate_approach_pose(obj['pose']),
                'description': f'Navigate to {obj["name"]}'
            }

            # Pick up object
            pick_action = {
                'type': 'manipulate',
                'action': 'pick',
                'object_id': obj['name'],
                'object_pose': obj['pose'],
                'description': f'Pick up {obj["name"]}'
            }

            # Determine appropriate storage location
            storage_location = self.determine_storage_location(obj['type'])
            if storage_location:
                # Navigate to storage
                navigate_to_storage = {
                    'type': 'navigate',
                    'target_pose': storage_location,
                    'description': f'Navigate to storage for {obj["name"]}'
                }

                # Place object
                place_action = {
                    'type': 'manipulate',
                    'action': 'place',
                    'target_location': storage_location,
                    'description': f'Place {obj["name"]} in storage'
                }

                cleanup_plan.extend([navigate_to_obj, pick_action, navigate_to_storage, place_action])

        return cleanup_plan

    def plan_path_to_pose(self, target_pose: Dict) -> List[Pose]:
        """Plan geometric path to target pose"""
        # This would interface with global planner
        # For simulation, return a simple path
        current_pose = self.get_current_robot_pose()

        path = []
        # Simple straight-line path (in practice, this would use proper path planning)
        steps = 10
        for i in range(steps + 1):
            ratio = i / steps
            x = current_pose['x'] + ratio * (target_pose['x'] - current_pose['x'])
            y = current_pose['y'] + ratio * (target_pose['y'] - current_pose['y'])

            pose = Pose()
            pose.position.x = x
            pose.position.y = y
            pose.position.z = 0.0

            path.append(pose)

        return path

    def plan_manipulation(self, object_pose: Dict, target_location: Dict) -> List[Dict]:
        """Plan manipulation trajectory for object interaction"""
        # Calculate approach, grasp, lift, transport, and place trajectories
        manipulation_plan = [
            {
                'phase': 'approach',
                'target': self.calculate_approach_pose(object_pose),
                'gripper_state': 'open'
            },
            {
                'phase': 'grasp',
                'target': object_pose,
                'gripper_state': 'close',
                'force': 20.0
            },
            {
                'phase': 'lift',
                'target': self.calculate_lift_pose(object_pose),
                'gripper_state': 'close'
            },
            {
                'phase': 'transport',
                'target': target_location,
                'gripper_state': 'close'
            },
            {
                'phase': 'place',
                'target': target_location,
                'gripper_state': 'open'
            }
        ]

        return manipulation_plan

    def extract_object_name(self, command: str) -> str:
        """Extract object name from command"""
        # Simple keyword extraction (in practice, use NLP)
        common_objects = ['cup', 'book', 'ball', 'bottle', 'phone', 'keys', 'glasses']

        command_lower = command.lower()
        for obj in common_objects:
            if obj in command_lower:
                return obj

        return 'unknown_object'

    def extract_location_name(self, command: str) -> str:
        """Extract location name from command"""
        command_lower = command.lower()

        # Check known locations
        for location in self.known_locations.keys():
            if location in command_lower:
                return location

        # Extract generic locations
        if 'kitchen' in command_lower:
            return 'kitchen_counter'
        elif 'table' in command_lower:
            return 'dining_table'
        elif 'couch' in command_lower:
            return 'couch'
        elif 'bed' in command_lower:
            return 'bed'

        return 'unknown_location'

    def get_known_locations(self) -> Dict:
        """Get dictionary of known locations"""
        return self.known_locations

    def update_environment(self, perception_result: Dict):
        """Update environment model with new perception data"""
        # Update known locations, objects, and maps based on new information
        pass
```

## 6. Control System Integration

### Real-time Control System:
```python
import threading
from geometry_msgs.msg import Twist, Pose
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import time

class ControlSystem:
    def __init__(self, control_frequency: float = 50.0, max_velocity: float = 0.5):
        self.control_frequency = control_frequency
        self.max_velocity = max_velocity
        self.current_velocity = Twist()
        self.is_active = False
        self.control_thread = None

    def follow_path(self, path: List[Pose]) -> bool:
        """Follow a geometric path with obstacle avoidance"""
        if not path:
            return False

        self.is_active = True

        try:
            for i, target_pose in enumerate(path):
                if not self.is_active:
                    break

                # Move to target pose with obstacle avoidance
                success = self.move_to_pose_with_avoidance(target_pose)
                if not success:
                    return False

                # Check for obstacles during movement
                if not self.check_safety():
                    return False

            return True

        finally:
            self.is_active = False
            self.stop_motion()

    def move_to_pose_with_avoidance(self, target_pose: Pose) -> bool:
        """Move to pose while avoiding obstacles"""
        # Calculate desired velocity towards target
        desired_twist = self.calculate_navigation_velocity(target_pose)

        # Check for obstacles in path
        obstacle_info = self.check_path_for_obstacles(desired_twist)

        if obstacle_info['obstacle_detected']:
            # Apply obstacle avoidance
            avoidance_twist = self.calculate_avoidance_velocity(
                desired_twist, obstacle_info
            )
            self.send_velocity_command(avoidance_twist)
        else:
            # Move directly towards target
            self.send_velocity_command(desired_twist)

        # Wait for movement to complete (simplified)
        time.sleep(0.1)

        return True

    def execute_manipulation(self, manipulation_plan: List[Dict]) -> bool:
        """Execute manipulation trajectory plan"""
        for phase in manipulation_plan:
            if not self.is_active:
                break

            # Execute manipulation phase
            success = self.execute_manipulation_phase(phase)
            if not success:
                return False

        return True

    def execute_manipulation_phase(self, phase: Dict) -> bool:
        """Execute a single manipulation phase"""
        phase_type = phase.get('phase', '')

        if phase_type == 'approach':
            return self.execute_approach_phase(phase)
        elif phase_type == 'grasp':
            return self.execute_grasp_phase(phase)
        elif phase_type == 'lift':
            return self.execute_lift_phase(phase)
        elif phase_type == 'transport':
            return self.execute_transport_phase(phase)
        elif phase_type == 'place':
            return self.execute_place_phase(phase)
        else:
            return False

    def execute_approach_phase(self, phase: Dict) -> bool:
        """Execute approach phase of manipulation"""
        target = phase.get('target', {})
        gripper_state = phase.get('gripper_state', 'open')

        # Move arm to approach position
        success = self.move_arm_to_pose(target)
        if success:
            # Set gripper state
            self.set_gripper_state(gripper_state)

        return success

    def execute_grasp_phase(self, phase: Dict) -> bool:
        """Execute grasp phase of manipulation"""
        target = phase.get('target', {})
        gripper_state = phase.get('gripper_state', 'close')
        force = phase.get('force', 20.0)

        # Move to precise grasp position
        success = self.move_arm_to_pose(target)
        if success:
            # Close gripper with specified force
            self.set_gripper_state(gripper_state, force=force)

        return success

    def execute_lift_phase(self, phase: Dict) -> bool:
        """Execute lift phase of manipulation"""
        target = phase.get('target', {})
        gripper_state = phase.get('gripper_state', 'close')

        # Lift object to safe height
        success = self.move_arm_to_pose(target)
        if success:
            # Maintain gripper state
            self.set_gripper_state(gripper_state)

        return success

    def execute_transport_phase(self, phase: Dict) -> bool:
        """Execute transport phase of manipulation"""
        target = phase.get('target', {})
        gripper_state = phase.get('gripper_state', 'close')

        # Move object to destination
        success = self.move_arm_to_pose(target)
        if success:
            # Maintain gripper state during transport
            self.set_gripper_state(gripper_state)

        return success

    def execute_place_phase(self, phase: Dict) -> bool:
        """Execute place phase of manipulation"""
        target = phase.get('target', {})
        gripper_state = phase.get('gripper_state', 'open')

        # Move to placement position
        success = self.move_arm_to_pose(target)
        if success:
            # Open gripper to release object
            self.set_gripper_state(gripper_state)

        return success

    def calculate_navigation_velocity(self, target_pose: Pose) -> Twist:
        """Calculate velocity command to reach target pose"""
        twist = Twist()

        # Calculate distance to target
        dx = target_pose.position.x - self.get_current_x()
        dy = target_pose.position.y - self.get_current_y()

        # Calculate angle to target
        target_angle = np.arctan2(dy, dx)
        current_angle = self.get_current_theta()

        # Calculate angular error
        angle_error = self.normalize_angle(target_angle - current_angle)

        # Set velocities (simplified proportional control)
        distance = np.sqrt(dx*dx + dy*dy)
        linear_vel = min(self.max_velocity, distance * 0.5)  # Proportional to distance
        angular_vel = angle_error * 1.0  # Proportional to angle error

        twist.linear.x = linear_vel
        twist.angular.z = angular_vel

        return twist

    def calculate_avoidance_velocity(self, desired_twist: Twist,
                                   obstacle_info: Dict) -> Twist:
        """Calculate velocity command with obstacle avoidance"""
        # This would implement more sophisticated obstacle avoidance
        # For now, simple reactive avoidance
        avoidance_twist = Twist()

        # Reduce forward speed near obstacles
        avoidance_twist.linear.x = max(0, desired_twist.linear.x * 0.3)

        # Add angular velocity to turn away from obstacles
        avoidance_twist.angular.z = desired_twist.angular.z + obstacle_info.get('avoidance_turn', 0.0)

        return avoidance_twist

    def check_path_for_obstacles(self, desired_twist: Twist) -> Dict:
        """Check path for obstacles"""
        # This would interface with perception system
        # Return obstacle information
        return {
            'obstacle_detected': False,
            'obstacle_distance': float('inf'),
            'avoidance_turn': 0.0
        }

    def send_velocity_command(self, twist: Twist):
        """Send velocity command to robot base"""
        # This would publish to cmd_vel topic
        pass

    def move_arm_to_pose(self, pose: Dict) -> bool:
        """Move robot arm to specified pose"""
        # This would generate and execute joint trajectory
        return True

    def set_gripper_state(self, state: str, force: float = 0.0):
        """Set gripper state (open/close)"""
        # This would control the gripper
        pass

    def check_safety(self) -> bool:
        """Check if it's safe to continue movement"""
        # This would interface with safety system
        return True

    def stop_motion(self):
        """Stop all robot motion"""
        stop_twist = Twist()
        self.send_velocity_command(stop_twist)

    def get_current_x(self) -> float:
        """Get current X position"""
        # This would interface with localization
        return 0.0

    def get_current_y(self) -> float:
        """Get current Y position"""
        # This would interface with localization
        return 0.0

    def get_current_theta(self) -> float:
        """Get current orientation"""
        # This would interface with localization
        return 0.0

    def normalize_angle(self, angle: float) -> float:
        """Normalize angle to [-pi, pi] range"""
        while angle > np.pi:
            angle -= 2 * np.pi
        while angle < -np.pi:
            angle += 2 * np.pi
        return angle
```

## 7. Safety and Emergency Systems

### Comprehensive Safety Manager:
```python
class SafetyManager:
    def __init__(self, collision_threshold: float = 0.5,
                 stability_margin: float = 0.1):
        self.collision_threshold = collision_threshold
        self.stability_margin = stability_margin
        self.emergency_stop = False
        self.safety_violations = []

    def is_safe_to_proceed(self) -> bool:
        """Check if it's safe to continue robot operation"""
        if self.emergency_stop:
            return False

        # Check for immediate collision risks
        if self.detect_immediate_collision_risk():
            self.trigger_safety_response('collision_risk')
            return False

        # Check for stability issues
        if self.detect_stability_issue():
            self.trigger_safety_response('stability_issue')
            return False

        # Check for other safety violations
        if self.detect_other_safety_issues():
            self.trigger_safety_response('other_safety_issue')
            return False

        return True

    def detect_immediate_collision_risk(self) -> bool:
        """Detect immediate collision risks"""
        # This would interface with proximity sensors and LiDAR
        # Check if obstacles are within collision threshold
        return False

    def detect_stability_issue(self) -> bool:
        """Detect stability issues (for humanoid robots)"""
        # Check center of mass position relative to support polygon
        # Check joint limits and torques
        return False

    def detect_other_safety_issues(self) -> bool:
        """Detect other potential safety issues"""
        # Check for excessive joint torques
        # Check for hardware failures
        # Check for communication timeouts
        return False

    def trigger_safety_response(self, issue_type: str):
        """Trigger appropriate safety response"""
        self.safety_violations.append({
            'type': issue_type,
            'timestamp': time.time(),
            'action_taken': 'emergency_stop'
        })

        # Execute emergency stop
        self.emergency_stop = True

        # Log safety violation
        print(f"Safety violation: {issue_type}")

        # In a real system, this might:
        # - Stop all robot motion
        # - Switch to safe posture
        # - Alert human operator
        # - Save system state for debugging
```

## 8. System Testing and Validation

### Integration Test Example:
```python
class AutonomousHumanoidTester:
    def __init__(self, humanoid_node: AutonomousHumanoidNode):
        self.humanoid = humanoid_node

    def test_voice_command_integration(self):
        """Test complete voice command pipeline"""
        test_commands = [
            "Bring me the red cup from the kitchen",
            "Go to the living room couch",
            "Clean up the table"
        ]

        for command in test_commands:
            print(f"Testing command: {command}")

            # Simulate voice command
            self.humanoid.voice_command_callback(String(data=command))

            # Wait for execution to complete
            start_time = time.time()
            while self.humanoid.is_executing and time.time() - start_time < 30:
                time.sleep(0.1)

            print(f"Command '{command}' completed")

    def test_navigation_integration(self):
        """Test navigation with obstacle avoidance"""
        # Set up test environment with known obstacles
        # Test path planning and execution
        pass

    def test_manipulation_integration(self):
        """Test object manipulation tasks"""
        # Set up objects in known positions
        # Test detection, approach, grasp, and placement
        pass

    def test_emergency_stop(self):
        """Test safety systems"""
        # Trigger safety conditions
        # Verify emergency stop functionality
        pass
```

## 9. Performance Optimization

### Optimized System Design:
- **Modular Architecture**: Independent subsystems for maintainability
- **Real-time Scheduling**: Priority-based task scheduling
- **Resource Management**: Efficient memory and computation usage
- **Fault Tolerance**: Graceful degradation when subsystems fail

## Summary

The Autonomous Humanoid project demonstrates the integration of all concepts learned throughout this textbook. The system combines:

1. **Voice Interface**: Natural language processing with Whisper and LLMs
2. **Perception**: Multi-sensor fusion for environment understanding
3. **Planning**: Cognitive planning for complex task execution
4. **Control**: Real-time motion control with safety monitoring
5. **Safety**: Comprehensive safety systems for reliable operation

This integrated approach enables robots to understand natural language commands, navigate complex environments, identify and manipulate objects, and interact safely with humans. The modular architecture allows for continuous improvement and adaptation to new tasks and environments.

The Autonomous Humanoid represents the convergence of Physical AI and embodied intelligence, demonstrating how AI systems can operate effectively in the physical world through careful integration of perception, cognition, and action.

## References

(These would be properly formatted in APA style in the final version)