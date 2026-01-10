import flet as ft
import psutil
import threading
import time

def main(page: ft.Page):
    # Configuración de la ventana
    page.title = "Monitor de Sistema Pro"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Controles de la interfaz
    titulo = ft.Text("Dashboard de Recursos", size=25, weight="bold", color="blue")
    
    cpu_label = ft.Text("Uso de CPU: 0%", size=20)
    cpu_progress = ft.ProgressBar(width=400, color="blue", bgcolor="#222222", value=0)
    
    ram_label = ft.Text("Uso de RAM: 0%", size=20)
    ram_progress = ft.ProgressBar(width=400, color="green", bgcolor="#222222", value=0)

    # Añadir controles a la página
    page.add(
        titulo,
        ft.Divider(height=20, color="transparent"),
        cpu_label,
        cpu_progress,
        ft.Divider(height=10, color="transparent"),
        ram_label,
        ram_progress
    )

    # Función que corre en segundo plano para actualizar los datos
    def actualizar_datos():
        while True:
            # Obtener métricas reales
            uso_cpu = psutil.cpu_percent(interval=1)
            uso_ram = psutil.virtual_memory().percent
            
            # Actualizar valores de los controles
            cpu_label.value = f"Uso de CPU: {uso_cpu}%"
            cpu_progress.value = uso_cpu / 100
            
            ram_label.value = f"Uso de RAM: {uso_ram}%"
            ram_progress.value = uso_ram / 100
            
            # Refrescar la página en el navegador
            page.update()
            time.sleep(0.5)

    # Iniciar el hilo de actualización
    hilo = threading.Thread(target=actualizar_datos, daemon=True)
    hilo.start()

# CONFIGURACIÓN CLAVE PARA DOCKER:
# host="0.0.0.0" permite conexiones externas
# port=8550 debe coincidir con el mapeo en docker-compose
ft.app(target=main, view=ft.AppView.WEB_BROWSER, host="0.0.0.0", port=8550)