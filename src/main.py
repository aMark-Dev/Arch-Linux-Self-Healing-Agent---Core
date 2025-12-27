from rich import print
import typer
import json
import core
import os

app = typer.Typer()

@app.command()
def analyze(command: str):

    response = core.analize_safety(command)
    print("\n[dim]Analyzing command safety...[/dim]")
    
    if "error" in response:
        print(f"\n[red]Error in analysis: {response}[/red]")
    
    score = response.get("risk_score", 10)
    if score >= 7:
        print(f"\n[red]High risk detected! Risk level: {score}[/red]")
        print(f"The command '{command}' is considered dangerous. Reason: {response.get('explanation', 'No explanation available.')}")
    else:
        print(f"\n[green]Command considered safe. Risk level: {score}[/green]")
        print(f"The command '{command}' is considered safe. Reason: {response.get('explanation', 'No explanation available.')}")

@app.command()
def fetch_error():
    error = core.fetch_error()
    if not error:
        print("\n[green]No critical errors found in the system.[/green]")
        return

    print(f"\n[dim]Latest critical system error: {error}[/dim]")
    
    response = core.analize_error_safety(error)
    if "error" in response:
        print(f"\n[red]Error in analysis: {response}[/red]")
        return

    core.save_to_history(response, error)
    print("\n[dim]Analysis saved to history.[/dim]")
    
    severity = response.get("severity", "unknown")
    print(f"\n[dim]Analyzing error safety...[/dim]")
    if severity in ["high", "critical"]:    
        print(f"\n[red]Critical error detected! Severity: {severity}[/red]")
        print(f"Problem summary: {response.get('problem_summary', 'No summary available.')}")
    else:
        print(f"\n[green]Error considered low severity. Severity: {severity}[/green]")
        print(f"Problem summary: {response.get('problem_summary', 'No summary available.')}")

    if "steps" in response:
        print("\n[dim]Suggested steps to fix:[/dim]")
        for step in response["steps"]:
            print(f" [cyan]➜[/cyan] {step}")
    else:
        print("\n[dim]No suggested steps available.[/dim]")

@app.command()
def view_history(limit: int = 5):

    name_log = "error_analysis_history.log"

    if not os.path.exists(name_log):
        print("\n[red]No analysis history found.[/red]")
        return
    
    with open(name_log, "r") as f:
        data = json.load(f)

    print(f"\n[dim]Displaying the last {limit} analyses from history:[/dim]\n")

    for entry in data[:limit]:
        ts = entry.get("timestamp", "N/A")
        summary = entry.get("analysis", {}).get("problem_summary", "N/A")
        print(f"[cyan]{ts}[/cyan] - [white]{summary}[/white]")
        print(f"[dim] Error original: {entry.get('raw_error', 'N/A')} [/dim]")

if __name__ == "__main__":
    app()