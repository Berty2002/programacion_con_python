# inventario.py
import json
import os
from rich import print as rprint

ARCHIVO_JSON = "stock.json"

def guardar_json(datos):
    """Guarda el diccionario de stock actual en el archivo JSON."""
    try:
        with open(ARCHIVO_JSON, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
    except Exception as e:
        rprint(f"[red]⚠ Error al guardar en el archivo JSON: {e}[/red]")

def cargar_json():
    """Carga el stock desde el archivo JSON. Si no existe, inicia vacío."""
    if not os.path.exists(ARCHIVO_JSON):
        # Si no lo tenés, crea uno vacío para evitar que rompa el flujo
        guardar_json({})
        return {}
    
    try:
        with open(ARCHIVO_JSON, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except Exception as e:
        rprint(f"[red]⚠ Error crítico al leer stock.json: {e}[/red]")
        return {}

# Cargamos el stock dinámicamente desde el archivo externo al iniciar
stock = cargar_json()

def solicitar_entrada_valida(mensaje, permitir_numerico=False):
    while True:
        entrada = input(mensaje).strip()
        if entrada == "":
            rprint("[red]⚠ El campo no puede estar vacío. Reintente.[/red]")
            continue
        if permitir_numerico:
            if not entrada.isdigit():
                rprint("[red]⚠ El valor debe ser un número entero válido. Reintente.[/red]")
                continue
            return int(entrada)
        return entrada.title()