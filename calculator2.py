import flet as ft
import math

def main(page: ft.Page):
    page.title = "iPhone Style Calculator"
    page.bgcolor = "#000000"
    page.window_width = 320
    page.window_height = 500
    page.padding = 0  # ลบ padding รอบๆ หน้าจอ

    current_input = ""

    result = ft.TextField(
        value="0",
        text_align="right",
        read_only=True,
        border=None,
        bgcolor="#000000",
        color="white",
        height=100,
        text_size=48,
        expand=True,
    )

    def button_click(e):
        nonlocal current_input
        text = e.control.text

        if text == "C":
            current_input = ""
            result.value = "0"
        elif text == "=":
            try:
                current_input = str(eval(current_input))
                result.value = current_input
            except:
                result.value = "Error"
        elif text == "sin":
            try:
                value = math.sin(math.radians(float(current_input)))
                current_input = str(value)
                result.value = current_input
            except:
                result.value = "Error"
        elif text == "√":
            try:
                value = math.sqrt(float(current_input))
                current_input = str(value)
                result.value = current_input
            except:
                result.value = "Error"
        else:
            current_input += text
            result.value = current_input

        page.update()

    def create_button(text, bgcolor, text_color="white", flex=1):
        return ft.Container(
            content=ft.TextButton(
                text=text,
                style=ft.ButtonStyle(
                    bgcolor=bgcolor,
                    color=text_color,
                    shape=ft.RoundedRectangleBorder(radius=40),
                    padding=20,
                    overlay_color="white10",
                    text_style=ft.TextStyle(size=24)
                ),
                on_click=button_click
            ),
            expand=flex,
            margin=5,
        )

    # ปุ่มตัวเลข + ปุ่มเครื่องหมาย + ปุ่มวิทยาศาสตร์
    button_rows = [
        [create_button("sin", "#555555"), create_button("√", "#555555")],  # เพิ่มแถว Scientific
        [create_button("7", "#333333"), create_button("8", "#333333"), create_button("9", "#333333"), create_button("*", "#FF9500")],
        [create_button("4", "#333333"), create_button("5", "#333333"), create_button("6", "#333333"), create_button("-", "#FF9500")],
        [create_button("1", "#333333"), create_button("2", "#333333"), create_button("3", "#333333"), create_button("+", "#FF9500")],
        [create_button("C", "#A5A5A5", "black"), create_button("0", "#333333"), create_button("/", "#FF9500"), create_button("=", "#FF9500")]
    ]

    layout = ft.Column(
        controls=[
            ft.Row(controls=[result], alignment=ft.MainAxisAlignment.END, expand=True),
            *[
                ft.Row(controls=row, alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                for row in button_rows
            ]
        ],
        spacing=5,
    )

    page.add(layout)

ft.app(target=main)
