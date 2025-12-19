import yaml
import click
from pathlib import Path
import platform
import os


def get_config_path():
    config_path = Path.home() / ".timeblock" / "config.yaml"
    return config_path

def load_config():
    config_path = get_config_path()
    with open(config_path, 'r') as file:
        config = yaml.safe_load(file) or {}
    return config

def save_config(config_dict):
    config_path = get_config_path()
    if config_path.exists():
        with open(config_path, 'r') as file:
            existing = yaml.safe_load(file) or {}
    else:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        existing = {}

    existing.update(config_dict)

    # Write back
    with open(config_path, 'w') as file:
        yaml.dump(existing, file)

def get_profile_path():
    system = platform.system()
    home = os.path.expanduser('~')

    if system == "Windows":
        import subprocess
        # Ask PowerShell where its profile is
        result = subprocess.run(
            ['powershell', '-Command', 'echo $PROFILE'],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    else:
        shell = os.environ.get('SHELL', '')
        if 'zsh' in shell:
            return os.path.join(home, ".zshrc")
        else:
            return os.path.join(home, ".bash_profile")

def install_shell_aliases():
    system = platform.system()
    profile_path = Path(get_profile_path())
    
    
    if not profile_path.exists():
        profile_path.parent.mkdir(parents=True, exist_ok=True)
        profile_path.touch()
    

    content = profile_path.read_text()
    

    if '# TimeBlock aliases' in content:
        click.echo("Aliases already installed")
        return
    
    
    if system == 'Windows':
        aliases = """
# TimeBlock aliases
function plan { timeblock open daily }
function planw { timeblock open weekly }
function planq { timeblock open quarterly }
"""
    else:  
        aliases = """
# TimeBlock aliases
alias plan='timeblock open daily'
alias planw='timeblock open weekly'
alias planq='timeblock open quarterly'
"""
    
    with open(profile_path, 'a') as f:
        f.write('\n' + aliases)
    
    click.echo(f"✓ Aliases installed to {profile_path}")
    click.echo(f"Restart your terminal or run: source {profile_path.name}")

