[Reading 65 lines from start (total: 65 lines, 0 remaining)]

﻿from __future__ import annotations
import json, re
from datetime import date
from pathlib import Path
from typing import Any
ROOT=Path(__file__).resolve().parents[1]
PAYLOAD_DIR=ROOT/"payloads"; ACCEPTED_DIR=ROOT/"accepted"; REJECTED_DIR=ROOT/"rejected"
REQUIRED=("name","phone","service","preferred_date","guests","notes")
PHONE=re.compile(r"^\+?[0-9][0-9\s\-()]{7,19}$")
def validate_payload(data:Any,today:date|None=None)->list[str]:
    errors=[]
    if not isinstance(data,dict): return ["Payload must be a JSON object."]
    for key in REQUIRED:
        if key not in data: errors.append(f"Missing required field: {key}.")
    for key in ("name","service","notes"):
        if key in data and (not isinstance(data[key],str) or not data[key].strip()):
            errors.append(f"'{key}' must be a non-empty string.")
    if "phone" in data and (not isinstance(data["phone"],str) or not PHONE.fullmatch(data["phone"].strip())):
        errors.append("'phone' must be a string containing a plausible phone number.")
    if "guests" in data:
        if isinstance(data["guests"],bool) or not isinstance(data["guests"],int): errors.append("'guests' must be an integer.")
        elif not 1<=data["guests"]<=20: errors.append("'guests' must be between 1 and 20.")
    if "preferred_date" in data:
        value=data["preferred_date"]
        if not isinstance(value,str): errors.append("'preferred_date' must be a string in YYYY-MM-DD format.")
        else:
            try:
                parsed=date.fromisoformat(value)
                if parsed.isoformat()!=value: errors.append("'preferred_date' must use YYYY-MM-DD format.")
                elif parsed<(today or date.today()): errors.append("'preferred_date' cannot be in the past.")
            except ValueError: errors.append("'preferred_date' is not a valid calendar date.")
    return errors
def make_summary(data:dict[str,Any],source_name:str)->dict[str,Any]:
    return {"record_type":"booking_request","source_payload":source_name,
      "customer":{"name":data["name"].strip(),"phone":data["phone"].strip()},
      "booking":{"service":data["service"].strip(),"preferred_date":data["preferred_date"],"guests":data["guests"],"notes":data["notes"].strip()},
      "workflow_status":"accepted_pending_human_review","human_review_required":True,
      "next_step":"Prepare a message or calendar draft only; do not send or book automatically."}
def process_payloads()->dict[str,int]:
    ACCEPTED_DIR.mkdir(exist_ok=True); REJECTED_DIR.mkdir(exist_ok=True)
    for folder in (ACCEPTED_DIR,REJECTED_DIR):
        for old in folder.iterdir():
            if old.is_file(): old.unlink()
    counts={"accepted":0,"rejected":0}
    for path in sorted(PAYLOAD_DIR.glob("*.json")):
        try:
            data=json.loads(path.read_text(encoding="utf-8-sig")); errors=validate_payload(data)
        except (json.JSONDecodeError,UnicodeDecodeError) as exc:
            data=None; detail=exc.msg if isinstance(exc,json.JSONDecodeError) else "file encoding could not be read"
            errors=[f"Invalid JSON: {detail}."]
        if errors:
            counts["rejected"]+=1
            original=path.read_text(encoding="utf-8-sig",errors="replace") if data is None else json.dumps(data,indent=2,ensure_ascii=False)+"\n"
            (REJECTED_DIR/f"{path.stem}.json").write_text(original,encoding="utf-8")
            (REJECTED_DIR/f"{path.stem}_reason.txt").write_text("REJECTED\n"+"\n".join("- "+e for e in errors)+"\n",encoding="utf-8")
        else:
            counts["accepted"]+=1
            summary=make_summary(data,path.name)
            (ACCEPTED_DIR/f"{path.stem}_summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return counts
if __name__=="__main__":
    result=process_payloads()
    print(f"Processed {result['accepted']+result['rejected']} payloads")
    print(f"Accepted: {result['accepted']}")
    print(f"Rejected: {result['rejected']}")