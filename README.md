# AI Orchestrator

A simple AI agent orchestration project using LangGraph and Ollama, demonstrating multi-agent workflows with automated quality control and human-in-the-loop (HITL) patterns.

## Overview

This project contains two example implementations:

- **swarm.py**: An autonomous multi-agent workflow with automated quality review
- **swarn_hitl.py**: A human-in-the-loop workflow requiring manual approval

## Features

### Autonomous Workflow (`swarm.py`)

- **Researcher Agent**: Generates technical research on a given topic
- **Summarizer Agent**: Creates concise executive summaries
- **Reviewer Router**: Automatically validates summary quality (word count, iteration limits)
- Iterative refinement until quality standards are met

### Human-in-the-Loop Workflow (`swarn_hitl.py`)

- **AI Summarizer**: Generates and refines summaries based on feedback
- **Human Approval**: Manual review and feedback loop
- **State Persistence**: Uses MemorySaver for conversation continuity
- Iterates until human approval is granted

## Requirements

- Python 3.12+
- Ollama with `qwen2.5-coder:14b` model

## Installation

1. Install dependencies:

```bash
pip install -e .
```

2. Ensure Ollama is running with the required model:

```bash
ollama pull qwen2.5-coder:14b
```

## Usage

### Run Autonomous Workflow

```bash
python swarm.py
```

### Run Human-in-the-Loop Workflow

```bash
python swarn_hitl.py
```

You'll be prompted to approve or provide feedback on the AI-generated summaries.

## Dependencies

- `langchain-ollama`: Integration with Ollama LLMs
- `langgraph`: State graph orchestration framework
- `langgraph-checkpoint`: State persistence and memory management

## How It Works

Both workflows use LangGraph's `StateGraph` to orchestrate agent interactions:

1. Define state structure using TypedDict
2. Create agent nodes as functions
3. Connect nodes with edges and conditional routing
4. Compile and execute the workflow

The HITL version adds checkpoint persistence to maintain conversation state across human interactions.
