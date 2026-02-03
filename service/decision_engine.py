def make_decision(anomaly_result, drift_result):
    decision = {
        "status": "NORMAL",
        "action": "NONE"
    }

    if anomaly_result["severity"] == "CRITICAL" and drift_result["drift"]:
        decision["status"] = "IMMINENT_FAILURE"
        decision["action"] = "SHUTDOWN_OR_MAINTENANCE"

    elif anomaly_result["anomaly"] and drift_result["drift"]:
        decision["status"] = "DEGRADATION_DETECTED"
        decision["action"] = "SCHEDULE_MAINTENANCE"

    elif anomaly_result["anomaly"]:
        decision["status"] = "TEMPORARY_OVERLOAD"
        decision["action"] = "MONITOR"

    elif drift_result["drift"]:
        decision["status"] = "ENVIRONMENT_CHANGE"
        decision["action"] = "RECALIBRATE_BASELINE"

    return decision
