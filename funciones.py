# funciones.py
from rich.console import Console
from rich.table import Table
from rich import print as rprint

# Importamos las herramientas de persistencia y memoria externa
from inventario import stock, solicitar_entrada_valida, guardar_json
from auditoria import registrar_auditoria

console = Console()

def agregar_producto():
    tabla_header = Table(show_header=False, border_style="cyan")
    tabla_header.add_row("[bold cyan]📥 MODULO: AGREGAR PRODUCTO[/bold cyan]")
    print()
    console.print(tabla_header)
    
    nombre = solicitar_entrada_valida("Nombre del producto: ")
    if nombre in stock:
        rprint(f"[yellow]⚠ El producto '{nombre}' ya existe en el sistema.[/yellow]")
        return

    categoria = solicitar_entrada_valida("Categoría a la que pertenece el producto: ")
    precio = solicitar_entrada_valida("Precio del producto: ", permitir_numerico=True)
    cantidad_stock = solicitar_entrada_valida("Cantidad inicial de stock: ", permitir_numerico=True)
    
    stock[nombre] = {"categoria": categoria, "precio": precio, "stock": cantidad_stock}
    
    # 💾 Guardamos cambios en el JSON
    guardar_json(stock)
    
    registrar_auditoria("AGREGAR", f"Se agregó '{nombre}' (Cat: {categoria}, Precio: ${precio}, Stock: {cantidad_stock})")
    
    rprint("\n[green]✔ ¡Producto agregado con éxito![/green]")
    
    stock_formateado = f"[bold red blink]⚠ {cantidad_stock}[/bold red blink]" if cantidad_stock <= 3 else f"{cantidad_stock}"
    
    tabla_confirmacion = Table(title="Detalles del Producto Registrado", title_style="italic white", show_lines=True)
    tabla_confirmacion.add_column("Dato", style="bold white")
    tabla_confirmacion.add_column("Valor Ingresado", style="green")
    tabla_confirmacion.add_row("Producto", nombre)
    tabla_confirmacion.add_row("Categoría", categoria)
    tabla_confirmacion.add_row("Precio", f"${precio}")
    tabla_confirmacion.add_row("Stock", stock_formateado)
    console.print(tabla_confirmacion)
    
    input("\nPresioná Enter para continuar...")

def visualizar_productos():
    if not stock:
        rprint("\n[red]El stock se encuentra vacío.[/red]")
        return

    tabla_productos = Table(title="📦 STOCK DE PRODUCTOS ACTUAL", title_style="bold magenta", show_lines=True)
    tabla_productos.add_column("PRODUCTO", style="cyan", no_wrap=True, header_style="bold cyan")
    tabla_productos.add_column("CATEGORÍA", style="green", header_style="bold green")
    tabla_productos.add_column("PRECIO", style="yellow", justify="right", header_style="bold yellow")
    tabla_productos.add_column("STOCK disponible", justify="center", header_style="bold white")
    
    for nombre, datos in stock.items():
        cant = datos['stock']
        if cant <= 3:
            stock_celda = f"[bold red blink]⚠ {cant}[/bold red blink]"
        else:
            stock_celda = f"[white]{cant}[/white]"
            
        tabla_productos.add_row(nombre, datos['categoria'], f"${datos['precio']}", stock_celda)
        
    print()  
    console.print(tabla_productos)
    input("\nPresioná Enter para continuar...")

def buscar_producto():
    tabla_header = Table(show_header=False, border_style="cyan")
    tabla_header.add_row("[bold cyan]🔍 MODULO: BUSCAR PRODUCTO[/bold cyan]")
    print()
    console.print(tabla_header)
    
    busqueda = input("Nombre del producto a buscar: ").strip().title()
    if busqueda in stock:
        rprint("\n[green]👻 ¡Producto encontrado![/green]")
        cant = stock[busqueda]['stock']
        stock_formateado = f"[bold red blink]⚠ {cant}[/bold red blink]" if cant <= 3 else f"{cant}"
        
        tabla_info = Table(title="Ficha Técnica del Producto", title_style="italic white", show_lines=True)
        tabla_info.add_column("Campo", style="bold white")
        tabla_info.add_column("Información", style="cyan")
        tabla_info.add_row("Nombre", busqueda)
        tabla_info.add_row("Categoría", f"[green]{stock[busqueda]['categoria']}[/green]")
        tabla_info.add_row("Precio", f"[yellow]${stock[busqueda]['precio']}[/yellow]")
        tabla_info.add_row("Stock actual", stock_formateado)
        console.print(tabla_info)
    else:
        rprint("[red]❌ No existe ese producto en el stock.[/red]")
    input("\nPresioná Enter para continuar...")

def modificar_producto():
    tabla_header = Table(show_header=False, border_style="cyan")
    tabla_header.add_row("[bold cyan]📝 MODULO: MODIFICAR PRODUCTO[/bold cyan]")
    print()
    console.print(tabla_header)
    
    busqueda = input("Nombre del producto que deseas modificar: ").strip().title()
    
    if busqueda in stock:
        while True:
            rprint(f"\n[yellow]Valores actuales de '{busqueda}':[/yellow]")
            cant_act = stock[busqueda]['stock']
            stock_act_formateado = f"[bold red blink]⚠ {cant_act}[/bold red blink]" if cant_act <= 3 else f"{cant_act}"
            
            tabla_actual = Table(show_lines=True)
            tabla_actual.add_column("Propiedad", style="bold white")
            tabla_actual.add_column("Valor Actual")
            tabla_actual.add_row("Categoría", stock[busqueda]['categoria'])
            tabla_actual.add_row("Precio", f"${stock[busqueda]['precio']}")
            tabla_actual.add_row("Stock", stock_act_formateado)
            console.print(tabla_actual)
            
            menu_campos = Table(title="¿Qué campo necesitás modificar?", title_style="bold yellow", show_header=False, show_lines=False)
            menu_campos.add_column("Num", style="bold yellow")
            menu_campos.add_column("Campo")
            menu_campos.add_row("1", "Modificar Categoría")
            menu_campos.add_row("2", "Modificar Precio")
            menu_campos.add_row("3", "Modificar Stock disponible")
            menu_campos.add_row("4", "Guardar cambios y regresar")
            print()
            console.print(menu_campos)
            
            opcion_campo = input("\nElegí una opción (1-4): ").strip()
            
            match opcion_campo:
                case "1":
                    nueva_cat = solicitar_entrada_valida("Nueva Categoría: ")
                    antigua_cat = stock[busqueda]["categoria"]
                    stock[busqueda]["categoria"] = nueva_cat
                    guardar_json(stock) # 💾 Persistencia inmediata
                    registrar_auditoria("MODIFICAR", f"'{busqueda}' -> Categoría cambió de '{antigua_cat}' a '{nueva_cat}'")
                    rprint("\n[green]✔ ¡Categoría actualizada![/green]")
                case "2":
                    nuevo_prec = solicitar_entrada_valida("Nuevo Precio: ", permitir_numerico=True)
                    antiguo_prec = stock[busqueda]["precio"]
                    stock[busqueda]["precio"] = nuevo_prec
                    guardar_json(stock) # 💾 Persistencia inmediata
                    registrar_auditoria("MODIFICAR", f"'{busqueda}' -> Precio cambió de ${antiguo_prec} a ${nuevo_prec}")
                    rprint("\n[green]✔ ¡Precio actualizado![/green]")
                case "3":
                    nuevo_stock = solicitar_entrada_valida("Nuevo Stock disponible: ", permitir_numerico=True)
                    antiguo_stock = stock[busqueda]["stock"]
                    stock[busqueda]["stock"] = nuevo_stock
                    guardar_json(stock) # 💾 Persistencia inmediata
                    registrar_auditoria("MODIFICAR", f"'{busqueda}' -> Stock cambió de {antiguo_stock} a {nuevo_stock}")
                    rprint("\n[green]✔ ¡Stock actualizado![/green]")
                case "4":
                    rprint("[green]\n💾 Todos los cambios fueron asegurados en disco. Regresando...[/green]")
                    break
                case _:
                    rprint("[red]⚠ Opción inválida. Intente de nuevo.[/red]")
            
            print("\n" + "-"*40)
            
    else:
        rprint("[red]❌ El producto no existe en el sistema. No se puede modificar.[/red]")
    input("\nPresioná Enter para continuar...")

def eliminar_producto():
    tabla_header = Table(show_header=False, border_style="cyan")
    tabla_header.add_row("[bold cyan]🗑️ MODULO: ELIMINAR PRODUCTO[/bold cyan]")
    print()
    console.print(tabla_header)
    
    eliminar = input("Nombre del producto a eliminar: ").strip().title()
    if eliminar in stock:
        eliminado = stock.pop(eliminar)
        
        # 💾 Guardamos cambios en el JSON (ya sin el producto)
        guardar_json(stock)
        
        registrar_auditoria("ELIMINAR", f"Se eliminó '{eliminar}' (Último Stock: {eliminado['stock']})")
        rprint("\n[green]👻 ¡Producto eliminado con éxito![/green]")
        
        tabla_info = Table(title="Comprobante de Baja de Producto", title_style="italic red", show_lines=True)
        tabla_info.add_column("Registro Removido", style="bold white")
        tabla_info.add_column("Datos Eliminados", style="red")
        tabla_info.add_row("Nombre", eliminar)
        tabla_info.add_row("Categoría", eliminado['categoria'])
        tabla_info.add_row("Precio", f"${eliminado['precio']}")
        tabla_info.add_row("Stock que había", f"{eliminado['stock']}")
        console.print(tabla_info)
    else:
        rprint("[red]❌ No existe ese producto en el stock.[/red]")
    input("\nPresioná Enter para continuar...")