import flet as ft
import yt_dlp
import os

print("--- INICIANDO PROGRAMA ---")

def main(page: ft.Page):
    print("1. Configurando página...")
    page.title = "Downloader Simple"
    page.theme_mode = "dark"
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"

   
    def descargar(e):
        print("Botón presionado!")
        if not txt_url.value:
            lbl_estado.value = "Pega un link primero"
            lbl_estado.color = "red"
            page.update()
            return

        lbl_estado.value = "Procesando..."
        btn_descargar.disabled = True
        page.update()

        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': '%(title)s.%(ext)s',
            'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3'}],
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([txt_url.value])
            lbl_estado.value = "¡Descargado con éxito!"
            lbl_estado.color = "green"
        except Exception as ex:
            print(f"Error descarga: {ex}")
            lbl_estado.value = "Error (mira la terminal)"
        
        btn_descargar.disabled = False
        page.update()

   
    print("2. Creando elementos visuales...")
    
    lbl_titulo = ft.Text("Descargador de Música", size=30, weight="bold")
    
    txt_url = ft.TextField(
        hint_text="Pega tu link aquí...",
        width=400
    )

 
    btn_descargar = ft.ElevatedButton(
        content=ft.Text("DESCARGAR"), 
        on_click=descargar,
        bgcolor="blue",
        color="white"
    )

    lbl_estado = ft.Text("Listo para usar")

    print("3. Agregando elementos a la ventana...")
  
    try:
        page.add(
            lbl_titulo,
            txt_url,
            btn_descargar,
            lbl_estado
        )
        print("4. Elementos agregados. Actualizando página...")
        page.update()
        print("--- ÉXITO: INTERFAZ CARGADA ---")
        
    except Exception as e:
        print(f"!!! ERROR CRÍTICO AL DIBUJAR: {e}")

print("--- ESPERANDO A FLET ---")
ft.app(target=main)