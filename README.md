# AI Image-to-Video Multi-Agent Pipeline
> FotoOwl AI Engineer Take-home Assignment
---
# Overview

This project implements an AI-powered multi-agent Image-to-Video generation pipeline using **LangGraph**. The system takes a folder of event images and a user prompt describing the desired video style, then automatically generates a structured storyboard, creates a Remotion React script, validates the generated code, and prepares it for rendering.

The pipeline demonstrates agent orchestration, Retrieval-Augmented Generation (RAG), structured outputs, compiler feedback loops, and modular AI system design.
---

# Objective

The objective of this project is to automate the complete image-to-video generation workflow without human intervention.

The pipeline accepts:

- A folder containing multiple event images
- A natural language user prompt
---

# Features

- Multi-Agent architecture using LangGraph
- Shared Pipeline State
- Structured outputs using Pydantic
- Image understanding using Gemini Vision
- Storyboard generation
- Local Retrieval-Augmented Generation (RAG)
- Automatic Remotion script generation
- Compiler retry loop
- Renderer node
- Modular architecture
- Easy extensibility

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Main programming language |
| LangGraph | Multi-agent orchestration |
| LangChain | LLM workflow |
| Google Gemini | Text and Vision models |
| ChromaDB | Local vector database |
| Pydantic | Structured outputs |
| Pillow | Image loading |
| Remotion | Video generation |
| python-dotenv | Environment management |

---

# System Architecture
The complete pipeline consists of six sequential AI agents.

1. Intent Parser
2. Image Analyzer
3. Storyboard Writer
4. Script Generator
5. Compiler
6. Renderer

Each agent reads from and updates a shared PipelineState object.

---

# LangGraph Workflow

```text
                 User Prompt
                      │
                      ▼
              Intent Parser
                      │
                      ▼
             Image Analyzer
                      │
                      ▼
           Storyboard Writer
                      │
                      ▼
           Script Generator
                      │
                      ▼
                 Compiler
               ┌──────────┐
        Success│          │Failure
               ▼          │
          Renderer        │
               │          │
               ▼          │
              END◄────────┘
```

---
# Shared Pipeline State

The LangGraph workflow uses a shared PipelineState object that allows all agents to communicate without directly interacting with each other.

The shared state stores:
- User Prompt
- Image Folder
- Video Intent
- Image Analysis
- Storyboard
- Remotion Script
- Compilation Status
- Compiler Errors
- Retry Count
- Render Output

---

# AI Agents

## 1. Intent Parser
### Purpose
Converts the user's natural language prompt into a structured VideoIntent object.

### Output

- Style
- Pacing
- Caption Tone
- Transition Style
- Duration
The structured intent is shared with every downstream agent.

---

## 2. Image Analyzer
### Purpose
Analyzes every uploaded image using Gemini Vision.

### Extracted Information

- Scene Description
- Objects
- Number of People
- Dominant Colors
- Mood
- Camera Motion

The analysis is stored as structured ImageAnalysis objects.

---

## 3. Storyboard Writer
### Purpose
Creates the complete video storyboard.

Before generating the storyboard, this agent retrieves style information from the local RAG database.

The generated storyboard contains:

- Scene Order
- Scene Duration
- Narration
- Captions
- Camera Motion
- Transitions
- Animations

---

## 4. Script Generator
### Purpose
Generates production-ready Remotion React code.

Before generation, the agent retrieves Remotion documentation from the RAG database to improve code quality.

If the compiler reports an error, the error is included in the prompt so the generator can produce a corrected version instead of retrying blindly.

---
## 5. Compiler
### Purpose
The Compiler validates the generated Remotion script before rendering. Instead of executing the script, it performs syntax validation and checks whether the generated code is complete and usable.

### Responsibilities

- Save the generated Remotion script
- Validate generated code
- Detect compilation errors
- Store compiler feedback
- Update compilation status

If the script contains errors, the Compiler updates the shared PipelineState with the error message and increments the retry counter.

---

## 6. Renderer
### Purpose
The Renderer is the final node in the workflow. It is responsible for preparing the validated Remotion script for rendering and storing the output path.

In this implementation, the renderer simulates the rendering stage by saving the generated script path. This design keeps the pipeline modular and allows integration with the actual Remotion rendering process in the future.

---

# Model Selection Rationale

The project uses **Google Gemini 2.0 Flash** for all AI agents.

### Why Gemini 2.0 Flash?
- Fast inference time
- Good reasoning capability
- Supports structured outputs
- Supports image understanding
- Cost-effective for multi-agent workflows
- Integrates seamlessly with LangChain

Using the same model across all agents also simplifies deployment and reduces maintenance complexity.

---

# Retrieval-Augmented Generation (RAG)

## Purpose
Large Language Models may generate incorrect or outdated information when working without external knowledge. To improve the quality and consistency of generated outputs, this project uses Retrieval-Augmented Generation (RAG).

Before generating a storyboard or Remotion script, the corresponding agent retrieves relevant documents from a local vector database.

---

## Vector Database

The project uses **ChromaDB** as a local vector database.

Advantages:
- Runs locally
- No cloud dependency
- Fast semantic search
- Easy integration with LangChain

---

## Collections
Two separate collections are maintained.

### 1. Style Guides Collection

Contains documents describing different video styles.

Examples:

- Cinematic
- Corporate
- Documentary
- Wedding
- Travel
- Emotional
- Upbeat

This collection is used by the Storyboard Writer to generate style-consistent storyboards.

---

### 2. Remotion Documentation Collection

Contains documentation related to Remotion.

Examples include:

- Composition
- Sequence
- Transition
- Image component
- Spring animation
- Timing
- Animation best practices

This collection is used by the Script Generator to generate more accurate React code.

---

## Chunking Strategy

Documents are divided into small text chunks before being stored in ChromaDB.

Chunking improves retrieval quality by allowing only the most relevant sections of a document to be returned instead of the entire file.

---

## Retrieval Approach

The workflow follows these steps:

1. Convert the user query into an embedding.
2. Perform similarity search in ChromaDB.
3. Retrieve the most relevant document chunks.
4. Include the retrieved context in the LLM prompt.
5. Generate the final output using both the retrieved knowledge and the user's request.

This approach reduces hallucinations and improves the consistency of generated outputs.

---

# Compiler Retry Mechanism

One of the key features of the workflow is the automatic retry loop.

If the Compiler detects an error:

1. The compiler stores the error message.
2. The retry counter is incremented.
3. The Script Generator receives the compiler feedback.
4. A corrected script is generated.
5. The Compiler validates the new script.

The process continues until:

- The script compiles successfully, or
- The maximum retry count is reached.

This feedback loop improves the quality of generated code without requiring manual intervention.

---

# Folder Structure

```
AI_Assignment/
│
├── agents/
│   ├── intent_parser.py
│   ├── image_analyzer.py
│   ├── storyboard_writer.py
│   ├── script_generator.py
│   ├── compiler.py
│   └── renderer.py
│
├── graph/
│   ├── workflow.py
│   └── state.py
│
├── models/
│   └── schemas.py
│
├── rag/
│   ├── style_guides/
│   ├── remotion_docs/
│   ├── chroma_db/
│   └── vector_store.py
│
├── tests/
├── output/
├── app.py
├── config.py
├── requirements.txt
├── README.md
└── .env.example
```

---

# Installation

Clone the repository and install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

---

# Running the Project

Execute the application using:

```bash
python app.py
```

The program will:

1. Read the user prompt.
2. Load images.
3. Execute the LangGraph workflow.
4. Generate the storyboard.
5. Produce the Remotion script.
6. Validate the generated code.
7. Store the output.

---

# Sample Output

The output directory contains generated artifacts such as:

- Structured Video Intent
- Image Analysis
- Storyboard
- Generated Remotion Script
- Compiler Status
- Render Output Path

---

## Known Limitations

- Rendering is simulated and does not generate a final MP4 video.
- Output quality depends on the Gemini API response.
- ChromaDB contains a limited set of style guides and Remotion documentation.
- Compiler validation performs basic checks and is not a replacement for a full TypeScript compiler.
- Large image datasets may increase processing time.
- During final testing, execution was limited by Google Gemini API quota availability. The pipeline is designed to generate outputs when a valid API key with available quota is provided.
---

# Future Improvements

The project can be extended with several additional features:

- Full Remotion video rendering
- Background music generation
- AI-generated voice narration
- Automatic subtitle generation
- Support for multiple vector databases
- Web-based user interface

---

# Conclusion
This project demonstrates a modular AI pipeline built using LangGraph, LangChain, Gemini, and ChromaDB. By combining multiple specialized agents with Retrieval-Augmented Generation and a compiler feedback loop, the system produces structured, context-aware outputs suitable for automated image-to-video generation.

The modular architecture allows new agents, retrieval sources, and rendering capabilities to be integrated with minimal changes, making the system scalable and easy to maintain.