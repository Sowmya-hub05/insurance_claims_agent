# Autonomous Insurance Claims Processing Agent

## Project Overview
This project simulates an **insurance claims triage agent**. It processes **First Notice of Loss (FNOL)** documents and automatically decides the correct workflow route for each claim.  

Instead of manually reviewing every claim, the agent:
1. Extracts important fields (policy number, insured name, incident details, damage estimate, etc.).
2. Validates mandatory information.
3. Applies routing rules (Fast Track, Manual Review, Investigation, Specialist Queue).
4. Outputs results in structured **JSON format**.
---

## Features
- **Two input modes**:
  - **Manual entry**: Program asks the user for claim details via `input()` prompts.
  - **Document upload**: Program reads `.docx` FNOL files using `python-docx` and extracts fields automatically.
- **Validation**: Detects missing mandatory fields.
- **Routing logic**:
  - Damage < 25,000 → Fast Track  
  - Missing mandatory fields → Manual Review  
  - Suspicious keywords (“fraud”, “staged”, “inconsistent”) → Investigation  
  - Claim type = injury → Specialist Queue  
- **JSON output**: Clear, structured results with reasoning.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Sowmya-hub05/insurance_claims_agent.git
   cd insurance_claims_agent
