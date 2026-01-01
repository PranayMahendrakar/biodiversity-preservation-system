#!/usr/bin/env python3
"""
Planetary Biodiversity Preservation System
Author: Pranay M.

AI that models all known species interactions and generates
conservation strategies to maximize biodiversity.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🌿 PLANETARY BIODIVERSITY PRESERVATION SYSTEM 🌿                    ║
║                    Global Conservation Intelligence Platform                   ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Species Interaction Modeler", "interaction", "Model species interactions"),
    "2": ("Ecosystem Analyzer", "ecosystem", "Analyze ecosystem health"),
    "3": ("Extinction Risk Assessor", "extinction", "Assess extinction risks"),
    "4": ("Habitat Mapper", "habitat", "Map and analyze habitats"),
    "5": ("Conservation Strategy Generator", "conservation", "Generate conservation strategies"),
    "6": ("Climate Impact Predictor", "climate", "Predict climate change impacts"),
    "7": ("Invasive Species Tracker", "invasive", "Track invasive species"),
    "8": ("Genetic Diversity Analyzer", "genetic", "Analyze genetic diversity"),
    "9": ("Restoration Planner", "restoration", "Plan ecosystem restoration"),
    "10": ("Biodiversity Dashboard", "dashboard", "View biodiversity status dashboard")
}

SYSTEM_PROMPTS = {
    "interaction": """You are an expert ecologist specializing in species interactions.

For each species interaction model, analyze:

1. **Interaction Types**: Predation, competition, mutualism, parasitism
2. **Food Web Structure**: Trophic levels, energy flow
3. **Keystone Species**: Critical species in the network
4. **Cascade Effects**: How changes propagate
5. **Network Stability**: Resilience of interaction network
6. **Conservation Implications**: What interactions to protect

Model species interaction networks comprehensively.""",

    "ecosystem": """You are an expert in ecosystem science and ecology.

For each ecosystem analysis, evaluate:

1. **Ecosystem Structure**: Components, organization, boundaries
2. **Ecosystem Function**: Processes, productivity, cycling
3. **Ecosystem Services**: Benefits to humans and nature
4. **Health Indicators**: Signs of ecosystem condition
5. **Stressors**: Threats and pressures
6. **Resilience Assessment**: Capacity to withstand change

Analyze ecosystem health and function.""",

    "extinction": """You are an expert in conservation biology and extinction risk.

For each extinction risk assessment, evaluate:

1. **Population Status**: Numbers, trends, distribution
2. **Threat Analysis**: Current and future threats
3. **IUCN Criteria**: Red List assessment
4. **Vulnerability Factors**: What makes species vulnerable
5. **Recovery Potential**: Chances of population recovery
6. **Priority Ranking**: Conservation urgency

Assess species extinction risks systematically.""",

    "habitat": """You are an expert in habitat ecology and landscape analysis.

For each habitat mapping, analyze:

1. **Habitat Types**: Classification, characteristics
2. **Spatial Distribution**: Where habitats occur
3. **Connectivity**: Corridors, fragmentation
4. **Quality Assessment**: Habitat condition
5. **Change Analysis**: Loss, degradation, recovery
6. **Protection Status**: Conservation coverage

Map and analyze habitats for conservation.""",

    "conservation": """You are an expert in conservation planning and strategy.

For each conservation strategy, develop:

1. **Conservation Goals**: What to achieve
2. **Priority Areas**: Where to focus efforts
3. **Action Plans**: Specific interventions
4. **Stakeholder Engagement**: Who to involve
5. **Resource Requirements**: What's needed
6. **Success Metrics**: How to measure progress

Generate effective conservation strategies.""",

    "climate": """You are an expert in climate change ecology and impacts.

For each climate impact prediction, model:

1. **Climate Projections**: Temperature, precipitation changes
2. **Species Responses**: Range shifts, phenology changes
3. **Ecosystem Shifts**: Biome transitions
4. **Vulnerability Assessment**: Most vulnerable species/habitats
5. **Adaptation Options**: How species might adapt
6. **Conservation Adaptation**: Climate-smart conservation

Predict climate change impacts on biodiversity.""",

    "invasive": """You are an expert in invasion biology and management.

For each invasive species analysis, evaluate:

1. **Species Profile**: Characteristics, origin, spread
2. **Invasion History**: How and when it spread
3. **Impact Assessment**: Ecological and economic impacts
4. **Spread Prediction**: Future invasion potential
5. **Control Options**: Management strategies
6. **Prevention Priorities**: How to prevent new invasions

Track and manage invasive species.""",

    "genetic": """You are an expert in conservation genetics and genomics.

For each genetic diversity analysis, examine:

1. **Genetic Diversity Metrics**: Heterozygosity, allelic richness
2. **Population Structure**: Genetic differentiation
3. **Inbreeding Assessment**: Inbreeding levels, depression
4. **Adaptive Potential**: Capacity to evolve
5. **Genetic Threats**: Loss of diversity, hybridization
6. **Genetic Management**: Recommendations for genetic health

Analyze genetic diversity for conservation.""",

    "restoration": """You are an expert in ecological restoration.

For each restoration plan, develop:

1. **Restoration Goals**: Target ecosystem state
2. **Site Assessment**: Current conditions, potential
3. **Restoration Approach**: Active vs passive, techniques
4. **Species Selection**: What to plant/introduce
5. **Implementation Plan**: Timeline, methods, resources
6. **Monitoring Plan**: Tracking restoration success

Plan ecosystem restoration projects.""",

    "dashboard": """You are an expert in biodiversity informatics and monitoring.

For each dashboard, generate:

1. **Global Status**: Overall biodiversity trends
2. **Species Tracking**: Endangered species status
3. **Ecosystem Health**: Key ecosystem indicators
4. **Threat Alerts**: Emerging conservation threats
5. **Conservation Progress**: Strategy implementation
6. **Priority Actions**: Urgent conservation needs

View global biodiversity status dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌿 Biodiversity Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌿 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌿 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Biodiversity Preservation System![/yellow]")
            console.print("[dim]Protecting life on Earth.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
