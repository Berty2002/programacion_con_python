# auditoria.py
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich import print as rprint

console = Console()
historial_auditoria = []

def registrar_auditoria(accion, detalle):
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    historial_auditoria.append({
        "fecha_hora": fecha_hora,
        "accion": accion,
        "detalle": detalle
    })

def visualizar_auditoria():
    tabla_header = Table(show_header=False, border_style="cyan")
    tabla_header.add_row("[bold cyan]📋 MODULO: AUDITORÍA DE SISTEMA[/bold cyan]")
    print()
    console.print(tabla_header)

    if not historial_auditoria:
        rprint("[yellow]No se registraron movimientos o cambios en esta sesión todavía.[/yellow]")
        input("\nPresioná Enter para continuar...")
        return

    tabla_auditoria = Table(title="📜 LOGS / HISTORIAL DE MOVIMIENTOS", title_style="bold blue", show_lines=True)
    tabla_auditoria.add_column("FECHA / HORA", style="white", justify="center", header_style="bold white")
    tabla_auditoria.add_column("ACCIÓN", style="bold", justify="center", header_style="bold white")
    tabla_auditoria.add_column("DETALLE DEL MOVIMIENTO", style="italic cyan", header_style="bold white")

    for reg in historial_auditoria:
        color_accion = "green" if reg["accion"] == "AGREGAR" else "yellow" if reg["accion"] == "MODIFICAR" else "red"
        accion_celda = f"[{color_accion}]{reg['accion']}[/{color_accion}]"
        tabla_auditoria.add_row(reg["fecha_hora"], accion_celda, reg["detalle"])

    console.print(tabla_auditoria)
    input("\nPresioná Enter para continuar...")