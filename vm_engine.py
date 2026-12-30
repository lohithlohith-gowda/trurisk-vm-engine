import json
import yaml
import requests
from datetime import datetime, timedelta

CISA_KEV_URL = "https://cisa.gov" + "/sites/default/files/feeds/known_exploited_vulnerabilities.json"
FIRST_EPSS_URL = "https://api." + "first.org" + "/data/v1/epss"

EXPOSURE_WEIGHT = {"internet-facing": 1.5, "isolated-internal": 0.8}
CRITICALITY_WEIGHT = {"Tier-1": 1.4, "Tier-2": 1.0, "Tier-3": 0.6}

def fetch_cisa_kev():
    print("[*] Fetching live CISA Known Exploited Vulnerabilities (KEV) feed...")
    resp = requests.get(CISA_KEV_URL, timeout=15)
    resp.raise_for_status()
    return {item["cveID"] for item in resp.json().get("vulnerabilities", [])}

def fetch_epss_scores(cve_list):
    if not cve_list:
        return {}
    print(f"[*] Querying FIRST EPSS API for {len(cve_list)} CVEs in batches...")
    scores = {}
    for i in range(0, len(cve_list), 100):
        batch = cve_list[i:i+100]
        resp = requests.get(FIRST_EPSS_URL, params={"cve": ",".join(batch)}, timeout=15)
        if resp.status_code == 200:
            for row in resp.json().get("data", []):
                scores[row["cve"]] = float(row["epss"])
    return scores

def calculate_trurisk_score(cvss, epss, is_kev, exposure, criticality):
    base_component = (cvss / 10.0) * 400
    exploit_component = (epss * 250) + (150 if is_kev else 0)
    raw_score = base_component + exploit_component

    multiplier = EXPOSURE_WEIGHT.get(exposure, 1.0) * CRITICALITY_WEIGHT.get(criticality, 1.0)
    final_score = min(1000, round(raw_score * multiplier))
    return final_score

def assign_sla(score):
    today = datetime.now()
    if score >= 800:
        return "P1 - CRITICAL (48 Hours)", (today + timedelta(hours=48)).strftime("%Y-%m-%d")
    elif score >= 550:
        return "P2 - HIGH (7 Days)", (today + timedelta(days=7)).strftime("%Y-%m-%d")
    elif score >= 300:
        return "P3 - MEDIUM (30 Days)", (today + timedelta(days=30)).strftime("%Y-%m-%d")
    else:
        return "P4 - LOW / DEFER (90 Days)", (today + timedelta(days=90)).strftime("%Y-%m-%d")

def main():
    with open("assets.yaml", "r", encoding="utf-8") as f:
        assets = yaml.safe_load(f).get("assets", {})

    with open("scan_results.json", "r", encoding="utf-8") as f:
        scan_data = json.load(f)

    kev_set = fetch_cisa_kev()

    all_cves = set()
    findings = []
    for result in scan_data.get("Results", []):
        target = result.get("Target", "unknown-asset")
        for vuln in result.get("Vulnerabilities", []):
            cve_id = vuln.get("VulnerabilityID")
            all_cves.add(cve_id)
            cvss = vuln.get("CVSS", {}).get("nvd", {}).get("V3Score", 5.0)
            findings.append({
                "asset": target,
                "cve": cve_id,
                "package": vuln.get("PkgName"),
                "fix": vuln.get("FixedVersion", "No patch yet"),
                "raw_severity": vuln.get("Severity"),
                "cvss": cvss
            })

    epss_map = fetch_epss_scores(list(all_cves))

    prioritized = []
    raw_critical_count = 0
    actionable_p1_count = 0

    for item in findings:
        if item["raw_severity"] == "CRITICAL":
            raw_critical_count += 1

        meta = assets.get(item["asset"], {"owner": "Unassigned", "exposure": "isolated-internal", "criticality": "Tier-2"})
        epss = epss_map.get(item["cve"], 0.01)
        is_kev = item["cve"] in kev_set

        score = calculate_trurisk_score(item["cvss"], epss, is_kev, meta["exposure"], meta["criticality"])
        priority, due_date = assign_sla(score)

        if "P1" in priority:
            actionable_p1_count += 1

        prioritized.append({
            **item,
            "owner": meta["owner"],
            "exposure": meta["exposure"],
            "epss": round(epss * 100, 2),
            "cisa_kev": "YES" if is_kev else "NO",
            "risk_score": score,
            "priority": priority,
            "sla_due": due_date
        })

    prioritized.sort(key=lambda x: x["risk_score"], reverse=True)

    report_lines = [
        "# Executive Vulnerability Governance & SLA Report",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M IST')}\n",
        "## Signal-to-Noise Reduction Summary",
        f"- **Total Findings Ingested:** {len(prioritized)}",
        f"- **Raw Scanner 'CRITICAL' Alerts:** {raw_critical_count}",
        f"- **Verified P1 Immediate Action Items (Score >= 800):** {actionable_p1_count}\n",
        "## Prioritized Remediation Queue\n",
        "| Risk Score | Priority & SLA | Due Date | Asset (Exposure) | CVE ID | CISA KEV | EPSS % | Package -> Fix | Owner |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |"
    ]

    for p in prioritized:
        report_lines.append(
            f"| **{p['risk_score']}**/1000 | {p['priority']} | {p['sla_due']} | "
            f"{p['asset']} ({p['exposure']}) | {p['cve']} | {p['cisa_kev']} | {p['epss']}% | "
            f"`{p['package']}` -> `{p['fix']}` | {p['owner']} |"
        )

    with open("EXECUTIVE_VM_REPORT.md", "w", encoding="utf-8") as out:
        out.write("\n".join(report_lines))

    print("[+] Done! Executive report written to EXECUTIVE_VM_REPORT.md")

if __name__ == "__main__":
    main()
