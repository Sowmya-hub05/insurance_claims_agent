import json
from docx import Document

# Step 1: Ask user for file path
file_path = input("Enter the path to your FNOL .docx file: ")

# Step 2: Read the document
doc = Document(file_path)
text = "\n".join([para.text for para in doc.paragraphs])

# Step 3: Simple field extraction function
def extract_field(text, keyword):
    for line in text.splitlines():
        if keyword.lower() in line.lower():
            return line.split(":")[-1].strip()
    return None

# Step 4: Build FNOL dictionary from docx content
fnol = {
    "policy_number": extract_field(text, "Policy Number"),
    "policyholder_name": extract_field(text, "Name of Insured"),
    "incident_date": extract_field(text, "Date of Loss"),
    "incident_time": extract_field(text, "Time"),
    "incident_location": extract_field(text, "Location of Loss"),
    "description": extract_field(text, "Description of Accident"),
    "claimant": extract_field(text, "Claimant"),
    "asset_type": extract_field(text, "Line of Business"),
    "asset_id": extract_field(text, "VIN"),
    "estimated_damage": extract_field(text, "Estimate Amount"),
    "claim_type": extract_field(text, "Claim Type"),
}

# Step 5: Validation
def validate_claim(fnol):
    mandatory_fields = ["policy_number", "policyholder_name", "incident_date", "claim_type", "estimated_damage"]
    missing = [field for field in mandatory_fields if not fnol.get(field)]
    return missing

# Step 6: Routing rules
def route_claim(fnol):
    missing = validate_claim(fnol)
    description = fnol.get("description", "").lower()
    damage = fnol.get("estimated_damage", 0)
    claim_type = fnol.get("claim_type", "").lower()

    if missing:
        return "Manual Review", f"Missing fields: {', '.join(missing)}"
    elif any(word in description for word in ["fraud", "inconsistent", "staged"]):
        return "Investigation", "Suspicious keywords in description"
    elif claim_type == "injury":
        return "Specialist Queue", "Claim type is injury"
    elif damage and damage.isdigit() and int(damage) < 25000:
        return "Fast Track", "Estimated damage below 25,000"
    else:
        return "Manual Review", "Default routing"

# Step 7: Final JSON output
def process_claim(fnol):
    route, reasoning = route_claim(fnol)
    missing = validate_claim(fnol)
    output = {
        "extractedFields": fnol,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reasoning
    }
    return json.dumps(output, indent=4)

print(process_claim(fnol))