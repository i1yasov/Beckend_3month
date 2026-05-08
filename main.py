import flet as ft
import datetime as dt

def main_page(page: ft.Page):
    page.title = 'Мое первое приложение '
    page.theme_mode = ft.ThemeMode.LIGHT

    hello_text = ft.Text(value='Hello world ')

    def on_button_click(_):
        #print(name_input.value)
        name = name_input.value.strip()
        now = dt.datetime.now().strftime('%Y:%m:%d - %H:%M:%S -')
        if name:
            print(name)
            hello_text.color = None
            hello_text.value = f'{now} Привет, {name}!'
            name_input.value = ''
        else:
            #print('Error')
            hello_text.value = 'Ошибка веддите имя '
            hello_text.color = ft.Colors.RED
        page.update()
    def tema(_):

        if page.theme_mode == ft.ThemeMode.LIGHT:
                page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT 
        page.update()



    name_input = ft.TextField(label = 'Введите имя',on_submit=on_button_click)
    elevated_button = ft.ElevatedButton('SEND',icon= ft.Icons.SEND,on_click=on_button_click)
    text_button = ft.TextButton('SEND', icon=ft.Icons.SEND)
    icon_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6,on_click=tema)



    page.add(hello_text, name_input,elevated_button,text_button,icon_button)

ft.app(main_page)


#ft.app(main.py,view = ft.AppView.WEB_BROWSER)
