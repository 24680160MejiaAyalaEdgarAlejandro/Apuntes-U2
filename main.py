import flet as ft
import random

def main(page: ft.Page):
    page.title = "PPT - Edgar"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    resultado = ft.Text("¡Elige tu jugada!", size=30, weight="bold", color="yellow")
    score = ft.Text("Tú: 0 | PC: 0", size=20)
    
    # Variables de puntos
    page.user_points = 0
    page.cpu_points = 0

    def jugar(e):
        opciones = ["Piedra", "Papel", "Tijera"]
        pc = random.choice(opciones)
        usuario = e.control.data
        
        if usuario == pc:
            res = f"Empate 🤝 (PC eligió {pc})"
        elif (usuario == "Piedra" and pc == "Tijera") or \
             (usuario == "Papel" and pc == "Piedra") or \
             (usuario == "Tijera" and pc == "Papel"):
            res = f"¡Ganaste! 🎉 ({usuario} vence a {pc})"
            page.user_points += 1
        else:
            res = f"Perdiste 😢 ({pc} vence a {usuario})"
            page.cpu_points += 1
            
        resultado.value = res
        score.value = f"Tú: {page.user_points} | PC: {page.cpu_points}"
        page.update()

    page.add(
        ft.Icon(ft.icons.GAMES, size=50, color="blue"),
        ft.Text("Piedra, Papel o Tijera", size=40, weight="bold"),
        score,
        ft.Divider(),
        resultado,
        ft.Row(
            [
                ft.ElevatedButton("🪨 Piedra", on_click=jugar, data="Piedra"),
                ft.ElevatedButton("📄 Papel", on_click=jugar, data="Papel"),
                ft.ElevatedButton("✂️ Tijera", on_click=jugar, data="Tijera"),
            ],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

ft.app(target=main)