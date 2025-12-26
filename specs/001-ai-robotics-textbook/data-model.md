# Data Model: AI Robotics Textbook

## Overview
This document defines the data models for the AI Robotics Textbook project, including entities, their attributes, relationships, and validation rules based on the feature specification requirements.

## Core Entities

### User Profile
**Description**: Represents a textbook user with technical background, preferences, and progress tracking information

**Attributes**:
- `id` (string, required): Unique identifier for the user
- `email` (string, required): User's email address for authentication
- `technicalBackground` (enum, required): User's technical expertise level (beginner, intermediate, advanced, expert)
- `preferredLanguage` (string, optional): Default language preference (default: "en")
- `createdAt` (datetime, required): Account creation timestamp
- `updatedAt` (datetime, required): Last update timestamp
- `preferences` (object, optional): Additional user preferences including content complexity settings

**Validation Rules**:
- Email must be a valid email format
- Technical background must be one of the defined enum values
- CreatedAt must be before updatedAt

### Textbook Content
**Description**: Structured educational material organized by modules with proper citations and references

**Attributes**:
- `id` (string, required): Unique identifier for the content piece
- `title` (string, required): Title of the content (chapter, section, etc.)
- `content` (string, required): Main content in Markdown/MDX format
- `module` (string, required): Module identifier (Robotic Control Systems, Digital Simulation, AI-Robot Integration, VLA)
- `chapter` (string, required): Chapter number within the module
- `wordCount` (integer, required): Number of words in the content
- `readTime` (integer, required): Estimated reading time in minutes
- `citations` (array, required): List of citations in APA format
- `peerReviewedSources` (integer, required): Count of peer-reviewed sources used
- `totalSources` (integer, required): Total count of sources used
- `fleschKincaidGrade` (float, required): Flesch-Kincaid grade level of the content
- `difficultyLevel` (enum, required): Content difficulty (beginner, intermediate, advanced)
- `createdAt` (datetime, required): Content creation timestamp
- `updatedAt` (datetime, required): Last update timestamp
- `version` (string, required): Content version for change tracking

**Validation Rules**:
- Word count must be between 6,000 and 8,000 for the complete textbook
- Peer reviewed sources must be at least 50% of total sources
- Flesch-Kincaid grade must be between 10-12
- Content must be in valid Markdown/MDX format

### Knowledge Base
**Description**: Database containing textbook content for chatbot queries

**Attributes**:
- `id` (string, required): Unique identifier for the knowledge base entry
- `contentId` (string, required): Reference to the textbook content
- `chunkText` (string, required): Chunked text content for vector storage
- `embedding` (array, required): Vector embedding of the text content
- `metadata` (object, required): Metadata including source, module, chapter
- `createdAt` (datetime, required): Entry creation timestamp

**Validation Rules**:
- Embedding must be a valid vector array
- ContentId must reference an existing textbook content
- ChunkText must be under the token limit for embedding model

### Personalization Settings
**Description**: User preferences for content complexity, language, and display options

**Attributes**:
- `id` (string, required): Unique identifier for the settings
- `userId` (string, required): Reference to the user profile
- `contentDifficulty` (enum, required): Preferred content difficulty level
- `autoAdjustDifficulty` (boolean, optional): Whether to auto-adjust based on user progress
- `translationEnabled` (boolean, optional): Whether translation features are enabled
- `translationLanguage` (string, optional): Preferred translation language (default: "ur")
- `displayPreferences` (object, optional): UI display preferences
- `createdAt` (datetime, required): Settings creation timestamp
- `updatedAt` (datetime, required): Last update timestamp

**Validation Rules**:
- UserId must reference an existing user profile
- Content difficulty must be one of the defined enum values
- Translation language must be a valid language code

### Chapter
**Description**: Individual sections of the textbook organized by topic with associated learning objectives

**Attributes**:
- `id` (string, required): Unique identifier for the chapter
- `moduleId` (string, required): Reference to the parent module
- `title` (string, required): Chapter title
- `number` (integer, required): Chapter number within the module
- `learningObjectives` (array, required): List of learning objectives for the chapter
- `contentId` (string, required): Reference to the textbook content
- `estimatedTime` (integer, required): Estimated completion time in minutes
- `prerequisites` (array, optional): List of prerequisite concepts
- `relatedTopics` (array, optional): List of related topics in other chapters
- `createdAt` (datetime, required): Chapter creation timestamp
- `updatedAt` (datetime, required): Last update timestamp

**Validation Rules**:
- Number must be positive
- ContentId must reference an existing textbook content
- ModuleId must reference an existing module

### Capstone Project
**Description**: Comprehensive exercise integrating all textbook concepts for practical application

**Attributes**:
- `id` (string, required): Unique identifier for the project
- `title` (string, required): Project title
- `description` (string, required): Detailed project description
- `requirements` (array, required): List of project requirements
- `learningOutcomes` (array, required): Learning outcomes to be demonstrated
- `modulesIntegrated` (array, required): List of modules that must be integrated
- `difficultyLevel` (enum, required): Project difficulty level
- `estimatedCompletionTime` (integer, required): Estimated time to complete in hours
- `evaluationCriteria` (array, required): Criteria for project evaluation
- `createdAt` (datetime, required): Project creation timestamp
- `updatedAt` (datetime, required): Last update timestamp

**Validation Rules**:
- Must integrate at least 3 of the 4 core modules
- Difficulty level must be one of the defined enum values

## Relationships

### User Profile → Personalization Settings
- One-to-one relationship
- A user has one personalization settings record

### User Profile → Progress Tracking
- One-to-many relationship (implied)
- A user can have progress records for multiple chapters/modules

### Textbook Content → Knowledge Base
- One-to-many relationship
- One content piece can have multiple knowledge base chunks

### Module → Chapter
- One-to-many relationship
- One module contains multiple chapters

### Chapter → Textbook Content
- One-to-one relationship
- Each chapter has one associated content piece

### Capstone Project → Modules
- Many-to-many relationship (through modulesIntegrated attribute)
- A project integrates multiple modules

## State Transitions (if applicable)

### Content Approval Workflow
1. **Draft**: Content is being created/edited
2. **Review**: Content is under review for quality and accuracy
3. **Approved**: Content is approved and published
4. **Archived**: Content is outdated and archived

### User Progress Tracking
1. **Not Started**: User hasn't started the chapter/module
2. **In Progress**: User has started but not completed
3. **Completed**: User has completed the chapter/module
4. **Reviewed**: User has reviewed the content (for advanced users)

## Indexes for Performance

### Required Indexes
- User Profile: Email (unique)
- Textbook Content: Module, Chapter (compound)
- Knowledge Base: ContentId
- Personalization Settings: UserId (unique)
- Chapter: ModuleId, Number (compound)

### Recommended Indexes
- User Profile: TechnicalBackground
- Textbook Content: FleschKincaidGrade
- Chapter: EstimatedTime