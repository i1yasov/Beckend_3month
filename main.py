import flet as ft
import datetime as dt
import random

def main_page(page: ft.Page):
    page.title = 'Мое первое приложение '
    page.theme_mode = ft.ThemeMode.LIGHT

    hello_text = ft.Text(value='Hello world ')
    greeting_histori = []
    histori_text = ft.Text('История приведствие :')

    favorite_names = []
    favorite_text = ft.Text('Любимые имена:')
    last_name = ''
    history_visible = True

    def on_button_click(_):
        nonlocal last_name
        #print(name_input.value)
        name = name_input.value.strip()
        now = dt.datetime.now().strftime('%Y:%m:%d - %H:%M:%S -')

        if name:
            #print(name)
            last_name = name
            hello_text.color = None
            hello_text.value = f'{now} Привет, {name}!'
            name_input.value = ''
            greeting_histori.append(f'{now} Привет, {name}!')
            print(greeting_histori)
            histori_text.value = 'История приведствий \n' + '\n'.join(greeting_histori)
        else:
            #print('Error')
            hello_text.value = 'Ошибка, веддите имя '
            hello_text.color = ft.Colors.RED
        page.update()

    def tema(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    def add_favorite(_):
        if last_name and last_name not in favorite_names:
            favorite_names.append(last_name)
        favorite_text.value = ('Любимые имена:\n' +'\n'.join(favorite_names))
        page.update()

    def show_morning(_):
        morning = []
        for item in greeting_histori:
            parts = item.split('-')
            time_part = parts[1].strip()
            hour = int(time_part.split(':')[0])
            if hour < 12:
                morning.append(item)
        histori_text.value = ('Утренние приветствия:\n' +'\n'.join(morning))
        page.update()

    def clear_history(_):
        greeting_histori.clear()
        histori_text.value = 'История приведствие:'
        page.update()
    def random_click(_):
        names = ['Алексей', 'Мария', 'Иван', 'Ольга', 'Бексултан']
        random_name = random.choice(names)
        name_input.value = random_name
        page.update()
    
    def hide_click(_):

        nonlocal history_visible
        history_visible = not history_visible
        histori_text.visible = history_visible
        page.update()

    name_input = ft.TextField(label='Введите имя',on_submit=on_button_click)
    elevated_button = ft.ElevatedButton('SEND',icon=ft.Icons.SEND,on_click=on_button_click)
    icon_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6,on_click=tema)
    clear_button = ft.IconButton(icon=ft.Icons.CLEAR,on_click=clear_history)
    star_button = ft.IconButton(icon=ft.Icons.STAR,on_click=add_favorite)
    random_button = ft.ElevatedButton('Случайное имя',icon=ft.Icons.PERSON,on_click=random_click)
    hide_button = ft.ElevatedButton('Скрыть/Показать историю',on_click=hide_click)

    page.add(hello_text,name_input,random_button,elevated_button,clear_button,
             icon_button,star_button,hide_button,histori_text,favorite_text)



ft.app(main_page)
