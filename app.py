def release_decision(evidence):
    required = ("requirements", "validation", "owner_approval")
    missing = [gate for gate in required if evidence.get(gate) is not True]
    return {"decision": "hold" if missing else "ready", "missing": missing}


if __name__ == "__main__":
    print(release_decision({"requirements": True, "validation": True}))
