# main.py
from rich.console import Console
from rich.table import Table
from rich import print as rprint

# Importamos las funciones de nuestros módulos personalizados
import funciones
import auditoria

console = Console()

def mostrar_menu():
    menu_tabla = Table(
        title="⛩️   SISTEMA DE GESTIÓN by AHG   ⛩️", 
        title_style="bold magenta", 
        show_header=True, 
        header_style="bold white on magenta",
        show_lines=False
    )
    menu_tabla.add_column("OPCIÓN", style="bold yellow", justify="center", width=8)
    menu_tabla.add_column("ACCIÓN DISPONIBLE", style="bold white", width=30)
    
    menu_tabla.add_row("1", "Agregar producto")
    menu_tabla.add_row("2", "Visualizar productos")
    menu_tabla.add_row("3", "Buscar producto")
    menu_tabla.add_row("4", "Modificar producto")
    menu_tabla.add_row("5", "Eliminar producto")
    menu_tabla.add_row("6", "Auditoría de cambios")
    menu_tabla.add_row("7", "Salir del sistema")
    
    print()  
    console.print(menu_tabla)

def ejecutar_sistema():
    opcion = "0"
    while opcion != "7":
        mostrar_menu()
        opcion = input("\nElegí una opción para continuar: ").strip()
        
        try:
            match opcion:
                case "1":
                    funciones.agregar_producto()
                case "2":
                    funciones.visualizar_productos()
                case "3":
                    funciones.buscar_producto()
                case "4":
                    funciones.modificar_producto()
                case "5":
                    funciones.eliminar_producto()
                case "6":
                    auditoria.visualizar_auditoria()
                case "7":
                    pass
                case _:
                    rprint("[red]⚠ Opción inválida. Intente de nuevo.[/red]")
                    input("\nPresioná Enter para continuar...")
        except Exception as e:
            rprint(f"\n[bold red]❌ Ocurrió un error inesperado: {e}[/bold red]")
            input("\nPresioná Enter para volver al menú principal...")
                
    rprint("[magenta]Gracias por usar el sistema de gestion   ⛩️by AHG⛩️[/magenta]")
    console.print("\n[yellow]Presioná Enter para salir del programa...[/yellow]")
    input()

if __name__ == "__main__":
    ejecutar_sistema()