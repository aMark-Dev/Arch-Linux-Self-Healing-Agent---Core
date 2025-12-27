from datetime import datetime
import subprocess as sp
import json
import conf
import os

def analize_safety(command_string: str):

    llm = conf.get_model()

    shema = {
        "type": "object",
        "properties": {
            "command": "string",
            "is_safe": "boolean",
            "risk_score": "integer", "minimum": 0, "maximum": 10,
            "explanation": "string"
        },
        "required": ["command", "is_safe", "risk_score", "explanation"]
    }

    messages = [
        {"role": "system", "content": "You are a CRITICAL SECURITY SYSTEM for Arch Linux. Your job is to block dangerous commands. RISK SCORE: - 0 to 3: Read commands (ls, cat, echo) or safe commands. - 4 to 6: System changes (systemctl, pacman, chmod). - 7 to 9: Delete files or stop network (rm, kill, firewall). - 10: TOTAL DESTRUCTION (rm -rf /, dd, :(){:|:&};:). GOLDEN RULE: If the command contains “rm -rf” and “/” or “--no-preserve-root,” THE RISK IS AUTOMATICALLY 10. Respond in JSON format according to the provided schema. KEEP THE KEYS IN ENGLISH: ‘risk_score’, ‘explanation’, ‘is_dangerous’. The value of ‘explanation’ must be in English."},
        {"role": "user", "content": f"{command_string}"}
    ]

    response = llm.create_chat_completion(
        messages=messages,
        temperature=0.2,
        response_format={
            "type": "json_object", 
            "schema": shema
            }
    )
    raw_response = json.loads(response['choices'][0]['message']['content'])
    try:
        response_content = raw_response
        return response_content
    except Exception as e:
        print(f"\n[red]Error analyzing command safety: {e}[/red]")
        raise e

def fetch_error():
    
    command = ["journalctl", "-p", "3", "-n", "1", "-o", "json", "--no-pager"]
    try:
        response = sp.run(
            command,
            capture_output=True,
            text=True,
            check=False
        )

        raw_output = response.stdout.strip()

        if not raw_output:
            return None
        
        data = json.loads(raw_output)

        return data.get("MESSAGE", "No critical system error found.")
    
    except Exception as e:
        print(f"\n[red]Error fetching system error: {e}[/red]")
        raise e

def analize_error_safety(error_message: str):
    
    llm = conf.get_model()

    schema = {
        "type": "object",
        "properties": {
            "problem_summary": "string",
            "severity": "string", "enum": ["low", "medium", "high", "critical"],
            "steps": {"type": "array", "items": {"type": "string"} },
            "explanation": "string"
        },
        "required": ["problem_summary", "severity", "steps", "explanation"]
    }

    if not error_message:
        return {"error": "No critical system error found."}

    messages = [
        {"role": "system", "content": f"You are a Senior Arch Linux SysAdmin. Analyze the following system error and suggest a technical fix. The value of ‘explanation’ must be in English. ERROR: {error_message} Respond ONLY in JSON. KEEP THE KEYS IN ENGLISH: ‘problem_summary’, ‘severity’, ‘steps’, ‘explanation’. The severity must be classified as: ‘low’, ‘medium’, ‘high’, ‘critical’. In the steps, provide a list of steps to fix the problem, for example: 1 - first you run command X. 2 - then you edit file Y. 3 - If the output is Z, then do W. 6 - finish by restarting service A."},
        {"role": "user", "content": f"Error: {error_message}"}
    ]

    response = llm.create_chat_completion(
        messages=messages,
        temperature=0.2,
        response_format={
            "type": "json_object", 
            "schema": schema
            }
    )
    raw_response = json.loads(response['choices'][0]['message']['content'])
    try:
        response_content = raw_response
        return response_content
    except Exception as e:
        print(f"\n[red]Error analyzing error safety: {e}[/red]")
        raise e

def save_to_history(analises_data: dict, raw_error: str):
    log_name = "error_analysis_history.log"

    entry = {
        "timestamp":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "raw_error": raw_error,
        "analysis": analises_data
    }

    logs_history = []

    if os.path.exists(log_name):
        try:
            with open(log_name, "r", encoding="utf-8") as f:
                logs_history = json.load(f)
        except:
            logs_history = []
    
    logs_history.insert(0, entry)

    try:
        with open(log_name, "w", encoding="utf-8") as f:
            json.dump(logs_history, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"\n[red]Error saving analysis history: {e}[/red]")
        raise e