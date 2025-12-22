---
sidebar_position: 2
---

# Chapter 2: Key Components of ROS 2 - Nodes, Topics, and Services

## Overview

This chapter delves into the fundamental communication patterns in ROS 2: Nodes, Topics, and Services. These components form the backbone of how different parts of a robotic system communicate with each other (Siciliano & Khatib, 2016; Foote, Lalancette, & Perez, 2020).

## Learning Objectives

By the end of this chapter, you will:
- Understand the concept of ROS 2 nodes and their role in robotic systems
- Learn how topics enable asynchronous message passing between nodes
- Explore services for synchronous request-response communication
- Apply these concepts to humanoid robot control systems

## 1. ROS 2 Nodes

A **Node** is the fundamental building block of a ROS 2 program. Nodes are processes that perform computation and communicate with other nodes through messages (Siciliano & Khatib, 2016). In a humanoid robot system, you might have separate nodes for:

- Sensor data processing (Thrun, Burgard, & Fox, 2005)
- Motor control (Khatib, 1986)
- Path planning (Howard et al., 2008)
- Perception (Sturm et al., 2012)
- Decision making (Colomé & Torras, 2018)

### Creating a Node

In ROS 2, nodes are created by inheriting from the `rclpy.Node` class (in Python) or using the appropriate class in other languages. Each node must have a unique name within the ROS graph.

```
Example Node Structure:
- Node Name: "leg_controller"
- Subscriptions: "left_leg_commands", "right_leg_commands"
- Publications: "left_leg_status", "right_leg_status"
- Services: "reset_legs", "calibrate_legs"
```

## 2. Topics and Publishers/Subscribers

**Topics** enable asynchronous communication between nodes using a publish-subscribe pattern (Siciliano & Khatib, 2016). A node publishes messages to a topic, and other nodes subscribe to that topic to receive the messages.

### Characteristics of Topics:
- **Asynchronous**: Publisher and subscriber don't need to run simultaneously (Quigley, Conley, & Gerkey, 2009)
- **Many-to-many**: Multiple publishers can publish to the same topic, multiple subscribers can listen to the same topic (Siciliano & Khatib, 2016)
- **Data flow**: Unidirectional from publisher to subscriber (Thrun, Burgard, & Fox, 2005)

### Use in Humanoid Robotics:
- Sensor data distribution (IMU, cameras, joint states) (Sturm et al., 2012)
- Command distribution to actuators (Khatib, 1986)
- Status updates across subsystems (Thrun, Burgard, & Fox, 2005)

## 3. Services

**Services** provide synchronous request-response communication between nodes (Siciliano & Khatib, 2016). A client sends a request to a service, and the service processes the request and sends back a response.

### Characteristics of Services:
- **Synchronous**: Client waits for the response (Quigley, Conley, & Gerkey, 2009)
- **One-to-one**: One client talks to one service server at a time (Siciliano & Khatib, 2016)
- **Request-Response**: Bidirectional communication for a single transaction (Thrun, Burgard, & Fox, 2005)

### Use in Humanoid Robotics:
- Calibration procedures (Khatib, 1986)
- State machine transitions (Colomé & Torras, 2018)
- Complex computation requests (Kober et al., 2020)
- Emergency stop commands (Fox et al., 1997)

## 4. Practical Implementation

### Node Implementation Example:
```
# Pseudocode for a simple sensor node
class SensorNode:
  def __init__(self):
    self.publisher = create_publisher(SensorData, 'sensor_topic')
    self.timer = create_timer(0.1, self.publish_sensor_data)

  def publish_sensor_data(self):
    msg = SensorData()
    # Populate message with sensor readings
    self.publisher.publish(msg)
```

### Topic Communication Example:
```
# Publisher in leg controller node
leg_command_publisher = create_publisher(LegCommand, 'left_leg/command')

# Subscriber in leg driver node
def leg_command_callback(msg):
    execute_leg_command(msg)

leg_command_subscriber = create_subscription(
    LegCommand,
    'left_leg/command',
    leg_command_callback
)
```

## 5. Best Practices

1. **Node Design**: Keep nodes focused on a single responsibility (Siciliano & Khatib, 2016)
2. **Topic Naming**: Use descriptive, consistent naming conventions (Quigley, Conley, & Gerkey, 2009)
3. **Message Types**: Use standard message types when possible (Thrun, Burgard, & Fox, 2005)
4. **QoS Settings**: Configure Quality of Service settings appropriately for your application (Foote, Lalancette, & Perez, 2020)
5. **Error Handling**: Implement robust error handling for communication failures (Fox et al., 1998)

## 6. Advanced Considerations for Humanoid Robots

Humanoid robots present unique challenges for ROS 2 communication (Siciliano & Khatib, 2016):

- **Real-time Requirements**: Some control loops require deterministic timing (Khatib, 1986)
- **High Bandwidth**: Sensor data (especially vision) can require high bandwidth (Sturm et al., 2012)
- **Reliability**: Critical control systems need reliable communication (Thrun, Burgard, & Fox, 2005)
- **Safety**: Communication failures should not cause unsafe robot behavior (Fox et al., 1997)

## Summary

Nodes, Topics, and Services form the communication infrastructure of ROS 2 (Siciliano & Khatib, 2016). Understanding these concepts is crucial for building complex robotic systems like humanoid robots, where multiple subsystems must coordinate seamlessly (Thrun, Burgard, & Fox, 2005). The publish-subscribe model works well for continuous data streams like sensor readings, while services are ideal for discrete operations like calibration or state changes (Quigley, Conley, & Gerkey, 2009).

In the next chapter, we'll explore how to bridge Python agents to ROS controllers and understand URDF for humanoid robots.

## References

For a complete list of references used in this textbook, please see the [References](../references.md) page.