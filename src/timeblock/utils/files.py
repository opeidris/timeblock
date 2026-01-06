from ..config import load_config
import webbrowser
import urllib.parse
from pathlib import Path
from textwrap import dedent

def createNote(period, current_date, note_location):
    human_readable = current_date["time"].strftime("%A, %B %d, %Y")
    weekly_note = f"{current_date['time'].year}-W{current_date['current_week']}"
    quarterly_note = f"{current_date['time'].year}-Q{current_date['quarter']}"

    if period == "daily":
        template = dedent(f"""

        # {human_readable}
        *Weekly Note:* [[{weekly_note}]]

        ## Weekly Goals
        ![[{weekly_note}##Weekly Goals]]

        ## Inbox
        -[] 

        ## Timeblocks

        ## Notes
        - 

        """).strip()
    elif period == "weekly":
        template = dedent(f"""

        # Week {current_date['current_week']} {current_date['time'].year}
        *Weekly Note:* [[{quarterly_note}]]

        ## Quarterly Goals
        ![[{quarterly_note}##Quarterly Goals]]

        ## Weekly Goals

        ## Inbox
        -[] 


        ## Notes
        - 

        """).strip()
    else:
        template = dedent(f"""

        # Q{current_date['quarter']} {current_date['time'].year}

        ## Quarterly Goals
        
        ## Inbox
        -[] 


        ## Notes
        - 

        """).strip()
    with open(f"{note_location}", "w", encoding="utf-8") as file:
        file.write(template)


def checkNote(period, note_name, current_date):
    config = load_config()
    note_location = Path(config["vault"]) / config["vault_location"] / period / f"{note_name}.md"
    vault_location = str(Path(config["vault_location"]) / period / note_name)
    if not note_location.exists():
        createNote(period, current_date, str(note_location))

    url=f"obsidian://open?vault={urllib.parse.quote(config['vault_name'])}&file={urllib.parse.quote(vault_location)}.md"
    webbrowser.open(url)
        




