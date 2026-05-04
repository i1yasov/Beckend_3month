import flet as fl 

def main_page(page: ft.Poge):
    hello_text = ft.Text(value='Hello world ')
    page.add(hello_text)

ft.app(main_page)
