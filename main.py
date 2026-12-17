from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.utils import get_color_from_hex
import math


# PALETA DE COLORES
AZUL_OSCURO = get_color_from_hex("#102A43")
AZUL = get_color_from_hex("#247BA0")
AZUL_CLARO = get_color_from_hex("#D9EEFF")
BLANCO = get_color_from_hex("#FFFFFF")
NEGRO = get_color_from_hex("#172B4D")
GRIS = get_color_from_hex("#F1F6FA")
CELESTE = get_color_from_hex("#A8D8F0")


class Tarjeta(BoxLayout):
    """Contenedor con fondo de color y esquinas redondeadas."""

    def __init__(self, color=BLANCO, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*color)
            self.rectangulo = RoundedRectangle(
                pos=self.pos, size=self.size, radius=[dp(12)]
            )
        self.bind(pos=self.actualizar_fondo, size=self.actualizar_fondo)

    def actualizar_fondo(self, *args):
        self.rectangulo.pos = self.pos
        self.rectangulo.size = self.size


class BotonRedondeado(Button):
    """Botón Kivy con fondo sólido y esquinas redondeadas."""

    def __init__(self, color_fondo=BLANCO, color_texto=NEGRO, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.color = color_texto
        self.bold = True
        with self.canvas.before:
            self.color_interno = Color(*color_fondo)
            self.rectangulo = RoundedRectangle(
                pos=self.pos, size=self.size, radius=[dp(12)]
            )
        self.bind(pos=self.actualizar_fondo, size=self.actualizar_fondo)

    def actualizar_fondo(self, *args):
        self.rectangulo.pos = self.pos
        self.rectangulo.size = self.size


class Calculadora(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.numero = "0"
        self.primer_numero = None
        self.operador = None
        self.nuevo_numero = False
        self.historial = []

        with self.canvas.before:
            Color(*AZUL_CLARO)
            self.fondo = RoundedRectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.actualizar_fondo, size=self.actualizar_fondo)

        principal = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        titulo = Label(
            text="MI CALCULADORA",
            color=AZUL_OSCURO,
            bold=True,
            font_size="25sp",
            size_hint_y=None,
            height=dp(55)
        )
        principal.add_widget(titulo)

        pantalla_box = Tarjeta(
            color=BLANCO,
            orientation="vertical",
            padding=dp(15),
            spacing=dp(5),
            size_hint_y=None,
            height=dp(145)
        )

        self.operacion_label = Label(
            text="Bienvenido",
            color=AZUL,
            halign="right",
            valign="middle",
            font_size="16sp",
            size_hint_y=0.35
        )
        self.operacion_label.bind(
            size=lambda instancia, valor: setattr(
                instancia, "text_size", valor
            )
        )

        self.pantalla = Label(
            text="0",
            color=AZUL_OSCURO,
            halign="right",
            valign="middle",
            font_size="38sp",
            bold=True,
            size_hint_y=0.65
        )
        self.pantalla.bind(
            size=lambda instancia, valor: setattr(
                instancia, "text_size", valor
            )
        )

        pantalla_box.add_widget(self.operacion_label)
        pantalla_box.add_widget(self.pantalla)
        principal.add_widget(pantalla_box)

        historial_btn = BotonRedondeado(
            text="VER HISTORIAL",
            color_fondo=AZUL_OSCURO,
            color_texto=BLANCO,
            size_hint=(1, None),
            height=dp(48)
        )
        historial_btn.bind(on_release=self.ver_historial)
        principal.add_widget(historial_btn)

        teclado = GridLayout(
            cols=4,
            spacing=dp(8),
            padding=dp(3)
        )

        botones = [
            "%", "√", "x²", "1/x",
            "CE", "C", "⌫", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "−",
            "1", "2", "3", "+",
            "±", "0", ".", "="
        ]

        for texto in botones:
            if texto in ["÷", "×", "−", "+", "="]:
                color_fondo = AZUL_OSCURO
                color_texto = BLANCO
            elif texto in [
                "CE", "C", "⌫", "%", "√", "x²", "1/x", "±"
            ]:
                color_fondo = CELESTE
                color_texto = AZUL_OSCURO
            else:
                color_fondo = BLANCO
                color_texto = NEGRO

            boton = BotonRedondeado(
                text=texto,
                color_fondo=color_fondo,
                color_texto=color_texto,
                font_size="20sp"
            )
            boton.bind(
                on_release=lambda instancia, t=texto: self.presionar(t)
            )
            teclado.add_widget(boton)

        principal.add_widget(teclado)
        self.add_widget(principal)

    def actualizar_fondo(self, *args):
        self.fondo.pos = self.pos
        self.fondo.size = self.size

    @staticmethod
    def formato(valor):
        if not math.isfinite(valor):
            return "Error"
        if valor == int(valor):
            return str(int(valor))
        return str(round(valor, 10))

    def actualizar(self):
        self.pantalla.text = self.numero

    def presionar(self, tecla):
        if tecla.isdigit():
            if self.numero == "Error":
                self.numero = "0"
            if self.nuevo_numero or self.numero == "0":
                self.numero = tecla
                self.nuevo_numero = False
            else:
                self.numero += tecla

        elif tecla == ".":
            if self.nuevo_numero or self.numero == "Error":
                self.numero = "0."
                self.nuevo_numero = False
            elif "." not in self.numero:
                self.numero += "."

        elif tecla == "C":
            self.numero = "0"
            self.primer_numero = None
            self.operador = None
            self.operacion_label.text = ""
            self.nuevo_numero = False

        elif tecla == "CE":
            self.numero = "0"

        elif tecla == "⌫":
            if self.numero != "Error":
                if len(self.numero) > 1:
                    self.numero = self.numero[:-1]
                    if self.numero in ("-", ""):
                        self.numero = "0"
                else:
                    self.numero = "0"

        elif tecla == "±":
            if self.numero != "Error":
                self.numero = self.formato(-float(self.numero))

        elif tecla == "%":
            if self.numero != "Error":
                self.numero = self.formato(float(self.numero) / 100)

        elif tecla == "√":
            if self.numero != "Error":
                valor = float(self.numero)
                self.numero = (
                    self.formato(math.sqrt(valor)) if valor >= 0 else "Error"
                )

        elif tecla == "x²":
            if self.numero != "Error":
                self.numero = self.formato(float(self.numero) ** 2)

        elif tecla == "1/x":
            if self.numero != "Error":
                valor = float(self.numero)
                self.numero = self.formato(1 / valor) if valor != 0 else "Error"

        elif tecla in ["+", "−", "×", "÷"]:
            if self.numero == "Error":
                return
            self.primer_numero = float(self.numero)
            self.operador = tecla
            self.operacion_label.text = f"{self.numero} {tecla}"
            self.nuevo_numero = True

        elif tecla == "=":
            if self.operador is not None and self.primer_numero is not None:
                n1 = self.primer_numero
                n2 = float(self.numero)
                signo = self.operador

                if signo == "+":
                    resultado = n1 + n2
                elif signo == "−":
                    resultado = n1 - n2
                elif signo == "×":
                    resultado = n1 * n2
                else:
                    if n2 == 0:
                        self.numero = "Error"
                        self.operacion_label.text = "No se puede dividir entre cero"
                        self.operador = None
                        self.primer_numero = None
                        self.actualizar()
                        return
                    resultado = n1 / n2

                resultado_texto = self.formato(resultado)
                operacion = (
                    f"{self.formato(n1)} {signo} "
                    f"{self.formato(n2)} = {resultado_texto}"
                )
                self.historial.append(operacion)
                self.operacion_label.text = (
                    f"{self.formato(n1)} {signo} {self.formato(n2)} ="
                )
                self.numero = resultado_texto
                self.operador = None
                self.primer_numero = None
                self.nuevo_numero = True

        self.actualizar()

    def ver_historial(self, instancia):
        contenido = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        encabezado = Label(
            text="MIS OPERACIONES",
            color=AZUL_OSCURO,
            bold=True,
            font_size="22sp",
            size_hint_y=None,
            height=dp(45)
        )
        contenido.add_widget(encabezado)

        subtitulo = Label(
            text="Aquí puedes consultar tus cálculos realizados",
            color=AZUL,
            font_size="13sp",
            size_hint_y=None,
            height=dp(30)
        )
        contenido.add_widget(subtitulo)

        scroll = ScrollView(do_scroll_x=False)
        lista = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=dp(5),
            size_hint_y=None
        )
        lista.bind(minimum_height=lista.setter("height"))

        if self.historial:
            for i, operacion in enumerate(reversed(self.historial), 1):
                tarjeta = Tarjeta(
                    color=GRIS,
                    orientation="horizontal",
                    padding=dp(12),
                    size_hint_y=None,
                    height=dp(60)
                )
                etiqueta = Label(
                    text=f"{i}.  {operacion}",
                    color=NEGRO,
                    halign="left",
                    valign="middle",
                    font_size="15sp"
                )
                etiqueta.bind(
                    size=lambda obj, valor: setattr(obj, "text_size", valor)
                )
                tarjeta.add_widget(etiqueta)
                lista.add_widget(tarjeta)
        else:
            vacio = Label(
                text="No hay operaciones todavía.\n¡Realiza tu primer cálculo!",
                color=AZUL_OSCURO,
                halign="center",
                size_hint_y=None,
                height=dp(100)
            )
            lista.add_widget(vacio)

        scroll.add_widget(lista)
        contenido.add_widget(scroll)

        botones_box = BoxLayout(
            spacing=dp(12),
            size_hint_y=None,
            height=dp(50)
        )

        popup = Popup(
            title="HISTORIAL DE OPERACIONES",
            content=contenido,
            size_hint=(0.9, 0.75),
            background="",
            background_color=BLANCO,
            separator_color=AZUL,
            auto_dismiss=False
        )

        borrar = BotonRedondeado(
            text="BORRAR HISTORIAL",
            color_fondo=AZUL,
            color_texto=BLANCO
        )
        cerrar = BotonRedondeado(
            text="CERRAR",
            color_fondo=AZUL_OSCURO,
            color_texto=BLANCO
        )

        def borrar_historial(*args):
            self.historial.clear()
            popup.dismiss()

        borrar.bind(on_release=borrar_historial)
        cerrar.bind(on_release=popup.dismiss)

        botones_box.add_widget(borrar)
        botones_box.add_widget(cerrar)
        contenido.add_widget(botones_box)

        popup.open()


class MiCalculadora(App):
    def build(self):
        self.title = "Mi Calculadora"
        sm = ScreenManager()
        sm.add_widget(Calculadora(name="calculadora"))
        return sm


if __name__ == "__main__":
    MiCalculadora().run()
