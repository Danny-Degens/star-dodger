# Agent Heartbeat - Handoff Document

## Current Architecture & Context
- **Project Structure**: `D:\Agent Heartbeat\` hosts the core MCP Python server that orchestrates periodic agent "pulses". `C:\agent-domains\` is the sandbox destination where the builder agents create web projects.
- **Server Execution**: The server is triggered directly via MCP from Claude Code (which automatically spawns it in the background as a NodeJS sub-process). `danny_visualizer.py` (Rich-based) is running in the PowerShell session to monitor pulse streams.
- **Agent Engines**: The server originally utilized Claude API exclusively via CLI mapping format. It has now been augmented with an `ollama_agent.py` router to utilize local `llama3.1:8b` parameters on loop without rate limits.

## What Was Fixed In This Session
1. **Ollama Integration & Formatting**: Swapped the failed `gemma4:latest` model parameter to `llama3.1:8b`. Gemma 4 successfully invoked file tools but failed to call `done()` gracefully, resulting in `agent finished with no output` crashes. `llama3.1:8b` resolves the API completion loop correctly.
2. **MCP Daemon Conflict Resolved**: Discovered a critical race condition where the Claude MCP bridge was automatically restarting `server.py` in the background and violently overwriting `heartbeat_state.json` updates with cached memory instances. Properly suspended and patched the configuration mapping at the OS level.
3. **Regex Fallbacks**: Small models inevitably drift when generating API `tool_calls`. Added a robust fallback parser block into `ollama_agent.py` to seamlessly execute tools if the local model accidentally prints `bash` JSON parameters directly into the markdown body (which it handles safely now).

## The Remaining Blocker (Why it's not deploying)
The orchestration server and `ollama_agent.py` hook are fundamentally working seamlessly. The agent actively attempts to execute shell commands like `gh repo create`. 

**The bottleneck:** The system prompt inside `heartbeat_state.json` (for the Danny Degen agent `88bccdb5` and `2c3a5b36`) is massively complex (~100 lines). It instructs the model to detect its task, write files, apply vercel templates, deploy via raw curl endpoints, rename pages, and log back to markdown—all in one sequence.
An 8 Billion parameter model (`llama3.1:8b` or `gemma4`) **does not have the attention span** to digest this array of logic gracefully. It immediately drifts, skipping steps (like trying to push a Github repo before crafting the files physically), and subsequently errors out in the background loop.

## Immediate Next Steps for Codex
1. **Prompt Strip-Down / Refactor Pipeline**: To utilize a local 8B model autonomously, you must heavily compress the massive prompt in `heartbeat_state.json`. Transform the meta-prompt into highly rigid, atomic tasks. 
2. **State Machine Augmentation**: Rather than telling the agent to complete 5 nested steps, consider writing an external Python script handler that sequentially feeds the agent ONE distinct task per pulse (e.g., Code this pulse -> Deploy next pulse -> Log next pulse).
3. **Validate Agent Tool Calling**: You can independently verify that the local tool execution loop is solid by modifying `heartbeat_state.json` with a simple "Write a hello world file and call done()" instruction to isolate testing.
