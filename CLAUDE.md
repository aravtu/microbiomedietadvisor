# MicrobiomeDietAdvisor

## Project Brief
Personalizes nutrition plans based on gut microbiome analysis

## Core Feature
Input microbiome test results and get personalized diet recommendations

## Tech Stack
Python/Flask/scikit-learn

## Category
medical

## Build Instructions

You are building this project autonomously. Follow this exact workflow:

### Step 1: Architecture (use architect sub-agent)
Have the architect sub-agent design the full system.
It will create ARCHITECTURE.md and BUILD_ORDER.md.

### Step 2: Implementation (use builder sub-agent)
Have the builder sub-agent implement all files from BUILD_ORDER.md.
Every file must be complete -- no stubs, no TODOs.

### Step 3: Frontend (use frontend-specialist sub-agent)
Have the frontend-specialist sub-agent build index.html.
It must be beautiful and fully functional.

### Step 4: Debug (use debugger sub-agent if anything is broken)
If any errors occur, invoke the debugger sub-agent to fix them.

### Step 5: Verify (use verifier sub-agent)
Have the verifier sub-agent run all checks.
Only proceed to done when verifier says READY TO PUSH.

## Quality Requirements
- App must start: python3 app.py runs without errors
- Frontend must work: index.html connects to backend
- README must be comprehensive
- No mention of automation tools in any user-facing content

## Do Not
- Ask questions -- just build
- Leave placeholder code
- Skip the verification step
- Mention ClawBot, automation, or AI in README or frontend
