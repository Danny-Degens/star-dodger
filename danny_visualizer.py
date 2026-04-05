import time
import json
import os
from datetime import datetime
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.align import Align
from rich.console import Console

LOG_FILE = r"D:\Agent Heartbeat\heartbeat_log.jsonl"
TASKS_FILE = r"C:\agent-domains\heartbeat_tasks_danny.md"
STATE_FILE = r"D:\Agent Heartbeat\heartbeat_state.json"
DANNY_HEARTBEAT_ID = "88bccdb5"

DANNY_FRAMES = [
r"""
     .::::.
    ::::::::.
    ::::  :::
    '::'  '::'
     ( o_o )
      > | <
       / \
    Building..
""",
r"""
     .::::.
    ::::::::.
    ::::  :::
    '::'  '::'
     (-_o )
      > | <
       / \
    Building....
""",
r"""
     .::::.
    ::::::::.
    ::::  :::
    '::'  '::'
     ( -_-)
     />  <\
       / \
    Building......
""",
r"""
     .::::.
    ::::::::.
    ::::  :::
    '::'  '::'
     ( o_-)
      > | <
       / \
    Building........
"""
]

def _parse_iso_utc_to_epoch(value):
    if not value:
        return 0
    try:
        return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp())
    except Exception:
        return 0

def _load_danny_cutoff():
    if not os.path.exists(STATE_FILE):
        return 0
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            state = json.load(f)
        hb = state.get(DANNY_HEARTBEAT_ID, {})
        return _parse_iso_utc_to_epoch(hb.get("workflow_start_ts"))
    except Exception:
        return 0


def get_latest_log():
    if not os.path.exists(LOG_FILE):
        return Text("No log file found.", style="red")
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        cutoff_ts = _load_danny_cutoff()
        entries = []
        for line in reversed(lines):
            try:
                data = json.loads(line.strip())
            except Exception:
                continue
            if data.get("heartbeat_id") != DANNY_HEARTBEAT_ID:
                continue
            if data.get("ts", 0) < cutoff_ts:
                continue
            entries.append(data)
            if len(entries) >= 8:
                break

        text = Text()
        if not entries:
            return Text("No Danny pulse entries after workflow reset.", style="grey69")

        for data in reversed(entries):
            ts = time.strftime('%H:%M:%S', time.localtime(data.get('ts', 0)))
            hid = data.get('heartbeat_id', 'unknown')
            result = data.get('result', '')
            if len(result) > 130:
                result = result[:127] + "..."

            color = "green" if any(tag in result for tag in ("ACTION", "DEPLOYED", "Appended")) else "cyan"
            if "error" in result.lower() or "timed out" in result.lower():
                color = "red"
            elif "no output" in result.lower():
                color = "grey69"

            text.append(f"[{ts}] ", style="white")
            text.append(f"{hid} ", style="yellow")
            text.append(f"{result}\n\n", style=color)
        return text
    except Exception as e:
        return Text(f"Error reading log: {e}", style="red")

def get_latest_tasks():
    if not os.path.exists(TASKS_FILE):
        return Text("No tasks file found.", style="red")
    try:
        with open(TASKS_FILE, 'r', encoding='utf-8') as f:
            lines = [l.strip() for l in f.readlines() if l.strip().startswith('|')]
        
        table = Table(box=box.MINIMAL, expand=True)
        table.add_column("Time", style="cyan", no_wrap=True)
        table.add_column("Stage", style="magenta")
        table.add_column("Notes", style="green")
        
        for line in lines[-20:]:  
            parts = [p.strip() for p in line.split('|')[1:-1]]
            if len(parts) >= 3:
                table.add_row(parts[0], parts[1], parts[2])
            elif len(parts) == 2:
                table.add_row(parts[0], parts[1], "")
        return table
    except Exception as e:
        return Text(f"Error reading tasks: {e}", style="red")

def generate_layout(idx):
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="middle", ratio=2),
        Layout(name="lower", ratio=3)
    )
    
    layout["middle"].split_row(
        Layout(name="danny_anim", size=25),
        Layout(name="log_panel", ratio=1)
    )
    
    spinners = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    sp = spinners[idx % len(spinners)]
    
    header = Panel(Align.center(Text(f"{sp} Danny Degen - Agent Dashboard {sp}", style="bold bright_magenta")), style="bold blue")
    
    # Animated Danny
    anim_frame = DANNY_FRAMES[(idx // 2) % len(DANNY_FRAMES)] # Slower animation
    danny_panel = Panel(
        Align.center(Text(anim_frame, style="bold yellow")),
        title="[bold green]Danny Degen[/]",
        border_style="green"
    )
    
    log_panel = Panel(
        get_latest_log(),
        title="[bold cyan]Latest Pulses[/]",
        border_style="cyan"
    )
    
    task_panel = Panel(
        get_latest_tasks(),
        title="[bold magenta]Ledger of Actions[/]",
        border_style="magenta",
        padding=(1, 2)
    )
    
    layout["header"].update(header)
    layout["danny_anim"].update(danny_panel)
    layout["log_panel"].update(log_panel)
    layout["lower"].update(task_panel)
    
    return layout

if __name__ == "__main__":
    console = Console()
    console.clear()
    idx = 0
    try:
        with Live(generate_layout(idx), refresh_per_second=4, screen=True) as live:
            try:
                while True:
                    time.sleep(0.25)
                    idx += 1
                    live.update(generate_layout(idx))
            except KeyboardInterrupt:
                pass
    except Exception as e:
        import traceback
        with open("C:\\agent-domains\\crash.log", "w") as f:
            f.write(traceback.format_exc())
            f.write("\n" + str(e))
        print("Crash logged to crash.log")
