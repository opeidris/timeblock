import click
from .config import save_config, load_config, install_shell_aliases
from .utils.files import checkNote
import datetime



@click.group()
def timeblock():
    pass

@timeblock.command()
def setup():
    """Sets up the inital config"""
    config = {
        "vault" : click.prompt("Please copy the path to your obsidian vault (include the vault name)", default="C:/Users/opeyi/Documents/Vault/myAwesomeLife" ),
        "vault_name": click.prompt("What is the name of your vault (Check next to Obsidian Settings):", default="myAwesomeLife"),
        "vault_location" : click.prompt("What folder do you want to create your Timeblock?", default="TimeBlock")
    }
    
    save_config(config)

    if click.confirm("Install shell aliases (plan, planw, planq?)", default=True):
        install_shell_aliases()


@timeblock.command()
def readc():
    click.echo(load_config())

@timeblock.group()
@click.pass_context
def open(ctx):
    """Opens relevant file in obsidian"""
    ctx.ensure_object(dict)
    today = datetime.date.today()
    ctx.obj['current_date'] = {"time": today, "current_week": int(today.strftime("%U")), "quarter": ((today.month-1) // 3) + 1,}

@open.command()
@click.pass_context
def daily(ctx):
    """Creates or Opens today's daily note"""
    current_date = ctx.obj['current_date']
    checkNote("daily", str(current_date['time']), current_date)
    

@open.command()
@click.pass_context
def weekly(ctx):
    """Creates or Opens the current weekly note"""
    
    current_date = ctx.obj['current_date']
    checkNote("weekly", f"{current_date['time'].year}-W{current_date['current_week']}", current_date)
    
    

@open.command()
@click.pass_context
def quarterly(ctx):
    """Creates or opens the current quarterly note"""
    current_date = ctx.obj['current_date']
    checkNote("quarterly", f"{current_date['time'].year}-Q{current_date['quarter']}", current_date)
    




if __name__ == '__main__':
    timeblock()