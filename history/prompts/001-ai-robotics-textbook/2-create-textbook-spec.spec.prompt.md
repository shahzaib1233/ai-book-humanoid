---
id: 2
title: Create Textbook Specification
stage: spec
date: 2025-12-20
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-ai-robotics-textbook
branch: 001-ai-robotics-textbook
user: unknown
command: /sp.specify
labels: ["specification", "textbook", "robotics", "ai", "education"]
links:
  spec: ./spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-ai-robotics-textbook/spec.md
  - specs/001-ai-robotics-textbook/checklists/requirements.md
tests:
  - none
---

## Prompt

Project: Hackathon I: Create a Textbook for Teaching Physical AI & Humanoid Robotics Course

Project Overview:
- Objective: To create an AI-driven textbook that teaches Physical AI and Humanoid Robotics, focusing on embodied intelligence and real-world applications using ROS 2, Gazebo, and NVIDIA Isaac.
- Core Tools: Spec-Kit Plus, Claude Code, Docusaurus, OpenAI Agents/ChatKit SDKs, FastAPI, Neon Serverless Postgres, Qdrant Cloud Free Tier.
- Deployment: The textbook will be deployed on GitHub Pages or Vercel with integrated chatbot and personalized features.

Core Deliverables:
1. **AI/Spec-Driven Book Creation:**
   - The textbook will be written using Docusaurus, incorporating advanced AI concepts and robotics technologies.
   - Deployment to GitHub Pages or Vercel for public access.

2. **Integrated RAG Chatbot:**
   - Build and embed a chatbot within the textbook that utilizes OpenAI's Agents/ChatKit SDKs and allows users to interact with the textbook's content.

3. **Bonus Features:**
   - Implement Claude Code Subagents for reusable intelligence.
   - Develop a user authentication system via better-auth.com, collecting user background data to personalize the textbook content.
   - Personalize content at the start of each chapter with a button for users to adjust content based on their technical expertise.
   - Implement a translation feature to offer Urdu content for users.

**Chapters & Modules Breakdown:**

- **Module 1: The Robotic Nervous System (ROS 2)**
   - Focus: Middleware for robot control.
   - Key Topics:
     - ROS 2 Nodes, Topics, and Services.
     - Bridging Python Agents to ROS controllers using rclpy.
     - Understanding URDF (Unified Robot Description Format) for humanoids.

- **Module 2: The Digital Twin (Gazebo & Unity)**
   - Focus: Physics simulation and environment building.
   - Key Topics:
     - Simulating physics, gravity, and collisions in Gazebo.
     - High-fidelity rendering and human-robot interaction in Unity.
     - Simulating sensors: LiDAR, Depth Cameras, and IMUs.

- **Module 3: The AI-Robot Brain (NVIDIA Isaac™)**
   - Focus: Advanced perception and training.
   - Key Topics:
     - NVIDIA Isaac Sim: Photorealistic simulation and synthetic data generation.
     - Isaac ROS: Hardware-accelerated VSLAM (Visual SLAM) and navigation.
     - Nav2: Path planning for bipedal humanoid movement.

- **Module 4: Vision-Language-Action (VLA)**
   - Focus: The convergence of LLMs and Robotics.
   - Key Topics:
     - Voice-to-Action: Using OpenAI Whisper for voice commands.
     - Cognitive Planning: Using LLMs to translate natural language ("Clean the room") into a sequence of ROS 2 actions.
     - Capstone Project: The Autonomous Humanoid. A final project where a simulated robot receives a voice command, plans a path, navigates obstacles, identifies an object using computer vision, and manipulates it.

**Constraints:**
- Word count: 6,000 to 8,000 words.
- Minimum 20 sources, with at least 50% peer-reviewed.
- The textbook should be interactive, with a chatbot capable of answe

## Response snapshot

Created a comprehensive specification for the AI Robotics Textbook project, including user scenarios, functional requirements, and success criteria. The spec covers the four core modules, personalization features, multilingual support, and interactive elements while maintaining technology-agnostic language.

## Outcome

- ✅ Impact: Complete feature specification created with user scenarios and measurable success criteria
- 🧪 Tests: none
- 📁 Files: 2 files created/updated
- 🔁 Next prompts: Plan creation for the textbook project
- 🧠 Reflection: Specification successfully translated technical requirements into user-focused, technology-agnostic requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A