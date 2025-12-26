---
sidebar_position: 2
---

# Chapter 11: Voice-to-Action with OpenAI Whisper and Cognitive Planning with LLMs

## Overview

This chapter explores voice-to-action systems that enable robots to understand spoken commands and execute them. We'll examine OpenAI Whisper for speech recognition and cognitive planning techniques using large language models to translate natural language into robotic actions.

## Learning Objectives

By the end of this chapter, you will:
- Understand speech recognition systems for robotics applications
- Learn to implement OpenAI Whisper for voice command processing
- Apply cognitive planning techniques for natural language to action mapping
- Integrate voice commands with robotic execution systems

## 1. Introduction to Voice-to-Action Systems

Voice-to-action systems enable natural human-robot interaction through spoken commands. These systems typically involve:

### Core Components:
- **Speech Recognition**: Converting speech to text
- **Natural Language Understanding**: Interpreting the meaning
- **Action Planning**: Converting understanding to executable actions
- **Execution Monitoring**: Ensuring successful completion

### Architecture:
```
Speech Input → Speech Recognition → Language Understanding → Action Planning → Robot Execution
     ↓               ↓                     ↓                      ↓                ↓
   Audio         Text Transcript      Intent/Entities       Robot Actions    Physical Action
```

### Challenges in Robotics Context:
- **Noisy Environments**: Background noise and robot sounds
- **Real-time Processing**: Immediate response requirements
- **Domain Adaptation**: Understanding robot-specific commands
- **Robustness**: Handling ambiguous or incomplete commands

## 2. OpenAI Whisper for Speech Recognition

### Whisper Overview:
OpenAI Whisper is a robust automatic speech recognition (ASR) system that:
- **Multilingual**: Supports multiple languages
- **Robust**: Handles various accents and background noise
- **Contextual**: Can use context to improve recognition
- **Real-time Capable**: Efficient enough for real-time applications

### Whisper Integration:
```python
import openai
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os
from typing import Dict, List, Optional

class WhisperVoiceInterface:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
        self.sample_rate = 16000  # Whisper expects 16kHz
        self.recording = False
        self.audio_buffer = []

    def record_audio(self, duration: float = 5.0) -> np.ndarray:
        """Record audio from microphone"""
        print(f"Recording for {duration} seconds...")
        audio_data = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype='float32'
        )
        sd.wait()  # Wait for recording to complete
        return audio_data.flatten()

    def transcribe_audio(self, audio_data: np.ndarray) -> str:
        """Transcribe audio using OpenAI Whisper"""
        # Save audio to temporary file (Whisper API requires file input)
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
            write(temp_file.name, self.sample_rate, audio_data.astype(np.float32))

            try:
                # Use Whisper API for transcription
                with open(temp_file.name, 'rb') as audio_file:
                    transcript = self.client.audio.transcriptions.create(
                        model="whisper-1",
                        file=audio_file,
                        response_format="text"
                    )
                return transcript
            finally:
                os.unlink(temp_file.name)  # Clean up temporary file

    def continuous_listening(self, callback_func, silence_threshold: float = 0.01):
        """Continuous listening with voice activity detection"""
        def audio_callback(indata, frames, time, status):
            if status:
                print(f"Audio status: {status}")

            # Simple voice activity detection based on amplitude
            amplitude = np.sqrt(np.mean(indata**2))

            if amplitude > silence_threshold and not self.recording:
                print("Voice detected, starting recording...")
                self.recording = True
                self.audio_buffer = []

            if self.recording:
                self.audio_buffer.extend(indata.flatten())

                # Stop recording if silence detected for a period
                if amplitude < silence_threshold:
                    if len(self.audio_buffer) > self.sample_rate * 0.5:  # At least 0.5s of audio
                        audio_array = np.array(self.audio_buffer)
                        transcript = self.transcribe_audio(audio_array)
                        callback_func(transcript)
                        self.recording = False
                        self.audio_buffer = []

        # Start continuous audio input
        with sd.InputStream(
            callback=audio_callback,
            channels=1,
            samplerate=self.sample_rate,
            blocksize=int(self.sample_rate * 0.1)  # 100ms blocks
        ):
            print("Listening... Press Ctrl+C to stop")
            while True:
                sd.sleep(100)

    def process_voice_command(self, audio_data: np.ndarray) -> Dict:
        """Process voice command and return structured result"""
        # Transcribe the audio
        transcript = self.transcribe_audio(audio_data)

        # Clean up the transcript
        cleaned_transcript = self.clean_transcript(transcript)

        # Check if it's a command for the robot
        if self.is_robot_command(cleaned_transcript):
            return {
                'success': True,
                'transcript': cleaned_transcript,
                'timestamp': np.datetime64('now')
            }
        else:
            return {
                'success': False,
                'transcript': cleaned_transcript,
                'reason': 'Not a robot command'
            }

    def clean_transcript(self, transcript: str) -> str:
        """Clean up transcription artifacts"""
        # Remove common transcription artifacts
        cleaned = transcript.strip()
        cleaned = cleaned.replace('[', '').replace(']', '')
        cleaned = ' '.join(cleaned.split())  # Remove extra whitespace
        return cleaned

    def is_robot_command(self, transcript: str) -> bool:
        """Determine if transcript contains a robot command"""
        robot_keywords = [
            'robot', 'move', 'go', 'come', 'stop', 'pick', 'place',
            'turn', 'rotate', 'walk', 'navigate', 'help', 'assist'
        ]

        transcript_lower = transcript.lower()
        return any(keyword in transcript_lower for keyword in robot_keywords)
```

## 3. Cognitive Planning with LLMs

### Cognitive Planning Architecture:
Cognitive planning involves high-level reasoning to translate natural language into sequences of robotic actions:

```python
import json
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class RobotAction:
    """Represents a single robot action"""
    action_type: str
    parameters: Dict[str, Any]
    description: str
    preconditions: List[str]
    effects: List[str]

class CognitivePlanner:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
        self.robot_capabilities = self.define_robot_capabilities()
        self.domain_knowledge = self.load_domain_knowledge()

    def define_robot_capabilities(self) -> Dict:
        """Define what the robot can do"""
        return {
            "navigation": {
                "actions": ["move_to", "navigate", "go_to", "approach"],
                "parameters": ["location", "x", "y", "orientation"],
                "description": "Move robot to specified location"
            },
            "manipulation": {
                "actions": ["pick", "grasp", "lift", "place", "drop", "move_object"],
                "parameters": ["object", "target_location"],
                "description": "Manipulate objects in the environment"
            },
            "perception": {
                "actions": ["look_at", "find", "detect", "identify"],
                "parameters": ["target", "object_type", "location"],
                "description": "Perceive and identify objects"
            },
            "communication": {
                "actions": ["speak", "say", "tell", "report"],
                "parameters": ["message", "recipient"],
                "description": "Communicate with humans"
            }
        }

    def load_domain_knowledge(self) -> Dict:
        """Load domain-specific knowledge for planning"""
        return {
            "locations": {
                "kitchen": {"x": 1.0, "y": 2.0, "description": "Room with appliances and food"},
                "living_room": {"x": 3.0, "y": 1.0, "description": "Main seating area"},
                "bedroom": {"x": 5.0, "y": 3.0, "description": "Sleeping area"},
                "office": {"x": 2.0, "y": 4.0, "description": "Work area"}
            },
            "objects": {
                "cup": {"type": "container", "size": "small", "grasp_method": "top_grasp"},
                "book": {"type": "flat", "size": "medium", "grasp_method": "side_grasp"},
                "ball": {"type": "spherical", "size": "small", "grasp_method": "power_grasp"}
            },
            "spatial_relations": {
                "on": "supported by surface",
                "in": "contained within",
                "near": "within 1 meter",
                "left_of": "to the left from robot perspective",
                "right_of": "to the right from robot perspective"
            }
        }

    def plan_from_command(self, command: str, environment_state: Dict) -> List[RobotAction]:
        """Generate action plan from natural language command"""
        system_prompt = f"""
        You are a cognitive planner that converts natural language commands into
        sequences of robotic actions. Given a command and the current environment state,
        create a detailed plan of actions the robot should execute.

        Robot capabilities: {json.dumps(self.robot_capabilities, indent=2)}
        Domain knowledge: {json.dumps(self.domain_knowledge, indent=2)}
        Current environment: {json.dumps(environment_state, indent=2)}

        Command: "{command}"

        Think step by step:
        1. Parse the command to understand the goal
        2. Identify objects, locations, and actions needed
        3. Consider the current environment state
        4. Generate a sequence of executable actions
        5. Ensure each action is feasible given robot capabilities

        Return the plan as a JSON array of actions with format:
        {{
            "action_type": "...",
            "parameters": {{"...": "..."}},
            "description": "..."
        }}
        """

        response = self.client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[{"role": "system", "content": system_prompt}],
            temperature=0.1  # Lower temperature for more consistent planning
        )

        try:
            # Extract JSON from response
            response_text = response.choices[0].message.content

            # Find JSON portion (might be wrapped in code blocks)
            import re
            json_match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', response_text)
            if json_match:
                json_str = json_match.group(1)
            else:
                # Try to find JSON directly
                json_start = response_text.find('[')
                json_end = response_text.rfind(']') + 1
                if json_start != -1 and json_end != 0:
                    json_str = response_text[json_start:json_end]
                else:
                    raise ValueError("Could not extract JSON from response")

            action_list = json.loads(json_str)

            # Convert to RobotAction objects
            robot_actions = []
            for action_dict in action_list:
                robot_action = RobotAction(
                    action_type=action_dict.get('action_type', 'unknown'),
                    parameters=action_dict.get('parameters', {}),
                    description=action_dict.get('description', ''),
                    preconditions=[],
                    effects=[]
                )
                robot_actions.append(robot_action)

            return robot_actions

        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error parsing LLM response: {e}")
            return self.fallback_plan(command)

    def fallback_plan(self, command: str) -> List[RobotAction]:
        """Generate a simple fallback plan if LLM fails"""
        # Simple rule-based fallback
        command_lower = command.lower()

        if any(word in command_lower for word in ['move', 'go', 'navigate']):
            return [RobotAction(
                action_type='navigation',
                parameters={'location': 'unknown'},
                description='Move to location',
                preconditions=[],
                effects=[]
            )]

        return []

    def validate_plan(self, plan: List[RobotAction], environment_state: Dict) -> bool:
        """Validate that the plan is executable in the current environment"""
        for action in plan:
            if not self.is_action_feasible(action, environment_state):
                return False
        return True

    def is_action_feasible(self, action: RobotAction, environment_state: Dict) -> bool:
        """Check if a single action is feasible"""
        if action.action_type == 'navigation':
            target_location = action.parameters.get('location')
            if target_location and target_location in self.domain_knowledge['locations']:
                return True
            return False

        elif action.action_type == 'manipulation':
            target_object = action.parameters.get('object')
            if target_object and target_object in self.domain_knowledge['objects']:
                return True
            return False

        return True  # For other action types, assume feasible
```

## 4. Voice Command Processing Pipeline

### Complete Voice-to-Action Pipeline:
```python
class VoiceToActionSystem:
    def __init__(self, whisper_api_key: str, llm_api_key: str):
        self.whisper_interface = WhisperVoiceInterface(whisper_api_key)
        self.cognitive_planner = CognitivePlanner(llm_api_key)
        self.robot_interface = self.initialize_robot_interface()
        self.conversation_context = []

    def initialize_robot_interface(self):
        """Initialize interface to robot control system"""
        # This would connect to actual robot
        # For simulation, we'll create a mock interface
        return MockRobotInterface()

    def process_voice_command(self, audio_data: np.ndarray) -> Dict:
        """Complete pipeline from audio to robot action"""
        try:
            # Step 1: Speech recognition
            transcript = self.whisper_interface.transcribe_audio(audio_data)
            print(f"Recognized: {transcript}")

            # Step 2: Cognitive planning
            environment_state = self.get_current_environment_state()
            action_plan = self.cognitive_planner.plan_from_command(
                transcript, environment_state
            )

            # Step 3: Plan validation
            if not self.cognitive_planner.validate_plan(action_plan, environment_state):
                return {
                    'success': False,
                    'error': 'Plan validation failed',
                    'transcript': transcript
                }

            # Step 4: Execute plan
            execution_result = self.execute_plan(action_plan)

            # Step 5: Update conversation context
            self.conversation_context.append({
                'command': transcript,
                'plan': [action.action_type for action in action_plan],
                'result': execution_result
            })

            return {
                'success': True,
                'transcript': transcript,
                'plan': action_plan,
                'execution_result': execution_result
            }

        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'transcript': 'Error processing command'
            }

    def get_current_environment_state(self) -> Dict:
        """Get current state of environment"""
        # This would interface with perception system
        # For now, return a mock environment
        return {
            'robot_position': {'x': 0.0, 'y': 0.0, 'theta': 0.0},
            'detected_objects': [
                {'id': 'cup_1', 'type': 'cup', 'location': {'x': 1.5, 'y': 2.0}},
                {'id': 'book_1', 'type': 'book', 'location': {'x': 2.0, 'y': 1.5}}
            ],
            'known_locations': list(self.cognitive_planner.domain_knowledge['locations'].keys())
        }

    def execute_plan(self, action_plan: List[RobotAction]) -> Dict:
        """Execute the planned actions on the robot"""
        results = []

        for i, action in enumerate(action_plan):
            try:
                # Execute action
                result = self.robot_interface.execute_action(action)
                results.append({
                    'action_index': i,
                    'action_type': action.action_type,
                    'success': result['success'],
                    'details': result.get('details', '')
                })

                if not result['success']:
                    return {
                        'success': False,
                        'completed_actions': results,
                        'failed_action': i,
                        'error': result.get('error', 'Unknown error')
                    }

            except Exception as e:
                return {
                    'success': False,
                    'completed_actions': results,
                    'failed_action': i,
                    'error': str(e)
                }

        return {
            'success': True,
            'completed_actions': results,
            'total_actions': len(action_plan)
        }

class MockRobotInterface:
    """Mock interface for robot control (for simulation)"""

    def execute_action(self, action: RobotAction) -> Dict:
        """Execute a single action on the robot"""
        print(f"Executing: {action.action_type} with {action.parameters}")

        # Simulate action execution
        import time
        time.sleep(0.5)  # Simulate execution time

        # For now, assume all actions succeed
        return {
            'success': True,
            'details': f'Action {action.action_type} completed successfully',
            'execution_time': 0.5
        }
```

## 5. Advanced Voice Processing Techniques

### Voice Activity Detection and Noise Reduction:
```python
import webrtcvad
from scipy import signal
import pyaudio

class AdvancedVoiceProcessor:
    def __init__(self):
        self.vad = webrtcvad.Vad(2)  # Aggressiveness mode 2
        self.sample_rate = 16000
        self.frame_duration = 30  # ms
        self.frame_size = int(self.sample_rate * self.frame_duration / 1000)

    def detect_voice_activity(self, audio_data: np.ndarray) -> List[bool]:
        """Detect voice activity in audio frames"""
        # Convert to 16-bit PCM
        audio_int16 = (audio_data * 32767).astype(np.int16)

        # Split into frames
        frames = []
        for i in range(0, len(audio_int16), self.frame_size):
            frame = audio_int16[i:i+self.frame_size]
            if len(frame) == self.frame_size:
                frames.append(frame.tobytes())

        # Apply VAD to each frame
        vad_results = []
        for frame in frames:
            is_speech = self.vad.is_speech(frame, self.sample_rate)
            vad_results.append(is_speech)

        return vad_results

    def apply_noise_reduction(self, audio_data: np.ndarray) -> np.ndarray:
        """Apply basic noise reduction"""
        # Simple spectral subtraction
        from scipy.fft import fft, ifft

        # Apply windowing to reduce artifacts
        windowed = audio_data * np.hanning(len(audio_data))

        # FFT
        fft_data = fft(windowed)

        # Estimate noise (assuming noise is in lower frequencies)
        magnitude = np.abs(fft_data)
        noise_floor = np.median(magnitude) * 0.1

        # Apply spectral subtraction
        enhanced_magnitude = np.maximum(magnitude - noise_floor, 0)

        # Reconstruct signal
        enhanced_fft = enhanced_magnitude * np.exp(1j * np.angle(fft_data))
        enhanced_audio = np.real(ifft(enhanced_fft))

        return enhanced_audio.astype(np.float32)
```

## 6. Context-Aware Command Processing

### Maintaining Conversation Context:
```python
class ContextAwarePlanner:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
        self.conversation_history = []
        self.current_context = {}

    def process_contextual_command(self, command: str,
                                 environment_state: Dict) -> List[RobotAction]:
        """Process command with consideration of conversation context"""

        # Build context-aware prompt
        context_prompt = self.build_context_prompt(command, environment_state)

        system_prompt = f"""
        You are a context-aware robot assistant. Consider the conversation history
        and current environment when interpreting commands.

        Conversation history:
        {self.format_conversation_history()}

        Current environment state:
        {json.dumps(environment_state, indent=2)}

        User command: "{command}"

        Interpret the command considering:
        1. Previous interactions and their outcomes
        2. Current environment and available objects
        3. Natural language references that may refer to previous context
        4. Implied actions based on conversation flow

        Generate appropriate action sequence.
        """

        response = self.client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": command}
            ]
        )

        # Update conversation history
        self.conversation_history.append({
            'user': command,
            'assistant_response': response.choices[0].message.content,
            'timestamp': np.datetime64('now')
        })

        # Parse and return action plan
        return self.parse_action_plan(response.choices[0].message.content)

    def format_conversation_history(self) -> str:
        """Format recent conversation history"""
        if not self.conversation_history:
            return "No previous conversation."

        recent_history = self.conversation_history[-5:]  # Last 5 exchanges
        formatted = []
        for exchange in recent_history:
            formatted.append(f"User: {exchange['user']}")
            formatted.append(f"Assistant: {exchange['assistant_response'][:100]}...")  # Truncate long responses

        return "\n".join(formatted)

    def resolve_contextual_references(self, command: str) -> str:
        """Resolve contextual references like 'it', 'there', 'the object'"""
        # This would use conversation history to resolve references
        # For example: "Pick it up" -> "Pick up the red cup"
        resolved_command = command

        # Simple example resolution
        if 'it' in command.lower() and self.conversation_history:
            # Find the last mentioned object
            last_object = self.get_last_mentioned_object()
            if last_object:
                resolved_command = command.lower().replace('it', last_object)

        return resolved_command

    def get_last_mentioned_object(self) -> str:
        """Get the last object mentioned in conversation"""
        for exchange in reversed(self.conversation_history):
            # Simple object detection (in practice, this would be more sophisticated)
            for obj_type in ['cup', 'book', 'ball', 'box']:
                if obj_type in exchange['user'].lower():
                    return obj_type
        return None
```

## 7. Error Handling and Recovery

### Robust Error Handling:
```python
class RobustVoiceToAction:
    def __init__(self, whisper_api_key: str, llm_api_key: str):
        self.voice_interface = WhisperVoiceInterface(whisper_api_key)
        self.planner = CognitivePlanner(llm_api_key)
        self.error_recovery_strategies = self.define_recovery_strategies()

    def define_recovery_strategies(self) -> Dict:
        """Define strategies for different types of errors"""
        return {
            'recognition_error': [
                'ask_for_repetition',
                'use_context_clues',
                'request_simpler_command'
            ],
            'planning_error': [
                'simplify_goal',
                'ask_for_clarification',
                'suggest_alternative_action'
            ],
            'execution_error': [
                'retry_action',
                'use_alternative_method',
                'report_failure_gracefully'
            ]
        }

    def handle_recognition_error(self, original_command: str,
                               error_details: str) -> str:
        """Handle speech recognition errors"""
        print(f"Recognition error: {error_details}")

        # Ask user to repeat or clarify
        recovery_prompt = f"""
        The speech recognition system had trouble understanding: "{original_command}"
        Please provide a clearer version of your command or rephrase it.
        """

        # In a real system, this would trigger a response to the user
        return recovery_prompt

    def handle_planning_error(self, command: str, error_details: str) -> str:
        """Handle planning errors"""
        print(f"Planning error: {error_details}")

        # Ask LLM for alternative interpretation
        recovery_prompt = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{
                "role": "user",
                "content": f"""
                The original command "{command}" could not be planned successfully.
                Suggest alternative ways to express this command or break it down
                into simpler steps that a robot could understand.
                """
            }]
        )

        return recovery_prompt.choices[0].message.content
```

## 8. Performance Optimization

### Optimizing for Real-time Performance:
- **Caching**: Cache frequent command interpretations
- **Preprocessing**: Pre-process common command patterns
- **Parallel Processing**: Process speech and plan in parallel
- **Model Optimization**: Use optimized models for edge deployment

## Summary

Voice-to-action systems enable natural human-robot interaction through spoken commands. The integration of OpenAI Whisper for speech recognition with cognitive planning using LLMs creates powerful capabilities for understanding and executing complex natural language commands. Success requires careful attention to context, error handling, and real-time performance constraints. The system must be robust to various accents, background noise, and ambiguous commands while maintaining safety and reliability.

In the next chapter, we'll explore the capstone project: The Autonomous Humanoid that integrates all learned concepts.

## References

(These would be properly formatted in APA style in the final version)