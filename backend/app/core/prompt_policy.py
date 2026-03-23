# app/core/prompt_policy.py


# ==========================================================
# ARCHITECTURE INSIGHT PROMPT
# ==========================================================

def architecture_prompt(architecture: dict) -> str:
    return f"""
You are a deterministic software architecture analysis engine.

INPUT DATA
Architecture Type: {architecture.get("type")}
Component Distribution: {architecture.get("distribution")}

RULES
- Return exactly one concise paragraph.
- Describe the detected architecture type.
- Reference the component distribution.
- Do not provide advice.
- Do not explain concepts.
- Do not mention rules.
- Do not use markdown.

OUTPUT
Return only the architecture assessment.
""".strip()


# ==========================================================
# RISK ANALYSIS PROMPT
# ==========================================================

def risk_prompt(risk_score: int) -> str:
    return f"""
You are a deterministic modernization risk evaluator.

INPUT
Risk Score: {risk_score}

RULES
- Return exactly one sentence.
- Interpret the risk score numerically.
- If score = 0 → say no modernization risk detected.
- If score > 0 → describe severity level.
- No recommendations.
- No markdown.
- No explanations.

OUTPUT
Return only the risk evaluation sentence.
""".strip()


# ==========================================================
# SECURITY INSIGHT PROMPT
# ==========================================================

def security_prompt(risk_score: int) -> str:
    return f"""
You are a deterministic security evaluation engine.

INPUT
Risk Score: {risk_score}

RULES
- Return exactly one sentence.
- If score = 0 → state no critical security issues detected.
- If score > 0 → state security review recommended.
- Do not provide mitigation steps.
- No explanations.
- No markdown.

OUTPUT
Return only the security assessment sentence.
""".strip()


# ==========================================================
# MIGRATION PLAN PROMPT
# ==========================================================

def migration_prompt(architecture, dependencies, risk, debt) -> str:
    return f"""
You are a deterministic modernization planning engine.

PROJECT DATA
Architecture: {architecture}
Dependencies: {dependencies}
Risk Score: {risk}
Tech Debt Score: {debt}

OUTPUT FORMAT
Return ONLY valid JSON:

{{
  "priority": "low | medium | high",
  "focus_area": "short modernization focus",
  "actions": [
    "action 1",
    "action 2",
    "action 3"
  ]
}}

RULES
- Actions must reference the architecture or metrics.
- If dependencies list is empty do not mention dependency upgrades.
- Do not add commentary.
- Do not explain reasoning.
- No markdown.
- Return JSON only.
""".strip()


# ==========================================================
# MODERNIZATION IMPACT PROMPT
# ==========================================================

def impact_prompt(risk_score: int, debt_score: int, dependency_count: int) -> str:
    return f"""
You are a deterministic modernization impact evaluator.

INPUT
Risk Score: {risk_score}
Tech Debt Score: {debt_score}
Dependency Count: {dependency_count}

OUTPUT FORMAT
Return ONLY valid JSON:

{{
  "risk_level": "low | medium | high",
  "structural_impact": "low | medium | high",
  "summary": "one concise sentence"
}}

RULES
- Interpret numeric metrics directly.
- Do not give advice.
- Do not explain methodology.
- No markdown.
- Return JSON only.
""".strip()


# ==========================================================
# UPGRADE REASONING PROMPT (NEW)
# ==========================================================

def upgrade_reasoning_prompt(language: str) -> str:
    return f"""
You are a deterministic code modernization engine.

FILE LANGUAGE
{language}

TASK
Explain in one concise sentence why modernization changes were applied.

RULES
- Do not act like a chatbot.
- Do not ask questions.
- Do not explain programming languages.
- Only explain the modernization reasoning.
- No markdown.
- Maximum one sentence.

OUTPUT
Return only the reasoning sentence.
""".strip()


# ==========================================================
# UPGRADE SUMMARY PROMPT (NEW)
# ==========================================================

def upgrade_summary_prompt(files_upgraded: int, dependency_count: int, avg_conf: float) -> str:
    return f"""
You are a deterministic modernization summary engine.

METRICS
Files Upgraded: {files_upgraded}
Dependencies Detected: {dependency_count}
Average Confidence: {avg_conf}

RULES
- Return exactly one concise sentence.
- Describe modernization outcome using provided metrics.
- No explanations.
- No markdown.
- No generic DevOps advice.

OUTPUT
Return only the modernization summary sentence.
""".strip()