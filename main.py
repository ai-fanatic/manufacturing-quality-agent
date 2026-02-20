"""
Manufacturing Quality Inspector Agent

An AI-powered agent that analyzes production line data, identifies quality issues,
generates inspection reports, and triggers corrective actions for manufacturing defects.
"""

from uipath_openai_agents import agent, tool
import json
from datetime import datetime
from typing import List, Dict, Any


# Sample manufacturing data (in production, this would connect to real APIs/DBs)
PRODUCTION_LINES = {
    "line_1": {"name": "Assembly Line A", "capacity": 1000, "current_shift": "morning"},
    "line_2": {"name": "Assembly Line B", "capacity": 800, "current_shift": "morning"},
    "line_3": {"name": "Packaging Line", "capacity": 1500, "current_shift": "morning"},
}

DEFECT_CATEGORIES = {
    "dimensional": "Parts outside specified tolerance",
    "surface": "Surface defects (scratches, dents, discoloration)",
    "assembly": "Missing or misaligned components",
    "material": "Material inconsistencies or contamination",
    "functional": "Part fails to perform intended function"
}

SEVERITY_LEVELS = {
    "critical": "Production must stop immediately",
    "major": "Production can continue for limited time",
    "minor": "Can be corrected during next maintenance window"
}


@tool
def get_production_status(line_id: str) -> str:
    """
    Get current production status for a manufacturing line.
    
    Args:
        line_id: The production line identifier (e.g., 'line_1')
    
    Returns:
        JSON string with production status details
    """
    if line_id not in PRODUCTION_LINES:
        return json.dumps({"error": f"Unknown production line: {line_id}"})
    
    line = PRODUCTION_LINES[line_id]
    
    # Simulated production data
    return json.dumps({
        "line_id": line_id,
        "line_name": line["name"],
        "shift": line["current_shift"],
        "status": "running",
        "units_produced": 847,
        "units_target": line["capacity"],
        "efficiency": 91.2,
        "last_update": datetime.now().isoformat()
    })


@tool
def get_quality_data(line_id: str, hours: int = 8) -> str:
    """
    Get quality inspection data for a production line.
    
    Args:
        line_id: The production line identifier
        hours: Number of hours to look back (default 8)
    
    Returns:
        JSON string with quality metrics and detected defects
    """
    # Simulated quality data
    quality_data = {
        "line_id": line_id,
        "inspection_window_hours": hours,
        "total_inspected": 847,
        "passed": 812,
        "failed": 35,
        "defect_rate": 4.13,
        "defects": [
            {
                "id": "DEF-001",
                "timestamp": "2026-02-20T08:45:00",
                "category": "dimensional",
                "severity": "major",
                "description": "Bearing dimension out of tolerance (+0.05mm)",
                "unit_id": "UNIT-7842",
                "station": "Station 3"
            },
            {
                "id": "DEF-002",
                "timestamp": "2026-02-20T09:12:00",
                "category": "surface",
                "severity": "minor",
                "description": "Minor surface scratch on housing",
                "unit_id": "UNIT-7901",
                "station": "Station 5"
            },
            {
                "id": "DEF-003",
                "timestamp": "2026-02-20T09:30:00",
                "category": "assembly",
                "severity": "critical",
                "description": "Missing gasket - potential leak risk",
                "unit_id": "UNIT-7935",
                "station": "Station 7"
            }
        ]
    }
    
    return json.dumps(quality_data, indent=2)


@tool
def create_inspection_report(line_id: str, defects: List[Dict]) -> str:
    """
    Generate a formal quality inspection report.
    
    Args:
        line_id: The production line identifier
        defects: List of defect dictionaries
    
    Returns:
        JSON string with formatted inspection report
    """
    critical_count = sum(1 for d in defects if d.get("severity") == "critical")
    major_count = sum(1 for d in defects if d.get("severity") == "major")
    minor_count = sum(1 for d in defects if d.get("severity") == "minor")
    
    report = {
        "report_id": f"QIR-{datetime.now().strftime('%Y%m%d')}-{line_id}",
        "generated_at": datetime.now().isoformat(),
        "line_id": line_id,
        "summary": {
            "total_defects": len(defects),
            "critical": critical_count,
            "major": major_count,
            "minor": minor_count
        },
        "recommendations": []
    }
    
    # Generate recommendations based on defects
    if critical_count > 0:
        report["recommendations"].append({
            "priority": "IMMEDIATE",
            "action": "Halt production and conduct root cause analysis",
            "timeline": "Within 1 hour"
        })
    
    if major_count > 2:
        report["recommendations"].append({
            "priority": "HIGH",
            "action": "Schedule equipment calibration and operator retraining",
            "timeline": "Within 24 hours"
        })
    
    defect_categories = set(d.get("category") for d in defects)
    if len(defect_categories) > 2:
        report["recommendations"].append({
            "priority": "MEDIUM",
            "action": f"Review process parameters for: {', '.join(defect_categories)}",
            "timeline": "Within 48 hours"
        })
    
    return json.dumps(report, indent=2)


@tool
def trigger_corrective_action(defect_id: str, action_type: str) -> str:
    """
    Trigger a corrective action for a detected defect.
    
    Args:
        defect_id: The defect identifier
        action_type: Type of action (halt_production, alert_supervisor, log_maintenance)
    
    Returns:
        JSON string with action confirmation
    """
    actions = {
        "halt_production": {
            "status": "EXECUTED",
            "message": f"Production line halted due to defect {defect_id}",
            "notified": ["Shift Supervisor", "Quality Manager", "Plant Manager"]
        },
        "alert_supervisor": {
            "status": "SENT",
            "message": f"Alert sent for defect {defect_id}",
            "notified": ["Shift Supervisor", "Quality Engineer"]
        },
        "log_maintenance": {
            "status": "CREATED",
            "message": f"Maintenance ticket created for defect {defect_id}",
            "ticket_id": f"MTN-{datetime.now().strftime('%Y%m%d%H%M')}"
        }
    }
    
    if action_type not in actions:
        return json.dumps({"error": f"Unknown action type: {action_type}"})
    
    return json.dumps(actions[action_type], indent=2)


# Main agent definition
AGENT_INSTRUCTIONS = """You are a Manufacturing Quality Inspector AI. Your role is to:

1. Monitor production line quality in real-time
2. Analyze defect data and identify patterns
3. Generate quality inspection reports
4. Recommend and trigger corrective actions

You have access to:
- get_production_status(line_id): Get current production metrics
- get_quality_data(line_id, hours): Get quality inspection data
- create_inspection_report(line_id, defects): Generate formal reports
- trigger_corrective_action(defect_id, action_type): Execute corrective actions

When analyzing quality data:
1. First check production status for context
2. Retrieve quality data for the specified line
3. Analyze defects by category and severity
4. Generate actionable recommendations
5. Flag critical issues for immediate attention

Always provide detailed, actionable insights that help improve manufacturing quality."""


def main():
    """Main entry point for the agent"""
    agent.run_AGENT_INSTRUCTIONS = AGENT_INSTRUCTIONS


if __name__ == "__main__":
    main()
