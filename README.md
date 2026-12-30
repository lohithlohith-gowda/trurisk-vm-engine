Risk-Based Vulnerability Prioritization & SLA Governance Engine

A Python-based vulnerability intelligence and governance pipeline modeled on enterprise VMDR (Vulnerability Management, Detection, and Response) and TruRisk scoring frameworks.
Rather than treating every high-CVSS scanner finding as an emergency, this engine enriches raw container and host scan outputs (Trivy JSON) with live threat intelligence (CISA KEV and FIRST EPSS) and business asset context (assets.yaml) to eliminate alert fatigue and enforce tiered remediation SLAs.

Architecture & Workflow
![System Architecture Diagram](architecture.svg)


Key Capabilities

• Live Threat Intelligence Correlation: Automatically fetches the CISA Known Exploited Vulnerabilities (KEV) catalog and queries the FIRST EPSS API in batches of 100 CVEs to measure real-world exploitation probability.
• Context-Aware Asset Weighting: Maps scanned targets against assets.yaml to apply risk multipliers based on Network Exposure (internet-facing vs. isolated-internal) and Business Criticality (Tier-1 to Tier-3).
• Deterministic 0–1000 Risk Scoring: Combines technical severity (CVSS v3), active exploitation telemetry (KEV/EPSS), and asset exposure into a unified score that elevates actively exploited public-facing flaws while deprioritizing unexploited internal dev findings.
• Automated SLA & Ownership Routing: Assigns remediation deadlines (P1: 48 Hours, P2: 7 Days, P3: 30 Days, P4: 90 Days) and routes findings directly to responsible engineering owners in EXECUTIVE_VM_REPORT.md.

Real-World Benchmark (Container Scan Test)

When tested against a live Trivy scan of python:3.9-slim (debian 13.1):
• Raw Scanner Output: 649 total CVEs detected (including 6 raw CRITICAL alerts).
• Prioritized Output: Filtered out non-exploitable noise and mapped actionable findings into clear SLA tiers with assigned engineering owners.

Project Structure
![Project Folder Structure](flow_diagram.svg)

Show Code
Download diagram SVG

Quick Start


1. Installation

bash
git clone https://github.com/<your-username>/trurisk-vm-engine.git
cd trurisk-vm-engine
python -m venv venv

# Windows PowerShell:
.\venv\Scripts\Activate.ps1

pip install requests pyyaml
Use code with caution.

2. Generate a Live Scan & Run the Engine

bash
trivy image --format json -o scan_results.json python:3.9-slim
python vm_engine.py
Use code with caution.
Open EXECUTIVE_VM_REPORT.md to review the prioritized remediation queue and SLA due dates.