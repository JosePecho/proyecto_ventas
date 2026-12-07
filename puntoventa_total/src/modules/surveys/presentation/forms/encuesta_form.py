from django import forms

from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.shared.infrastructure.form_validation import ValidatedForm


class EncuestaForm(ValidatedForm):
    titulo = forms.CharField(max_length=120, widget=forms.TextInput(attrs={"class": "form-control"}))
    descripcion = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}),
    )
    fecha_inicio = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(
            format="%Y-%m-%dT%H:%M",
            attrs={"class": "form-control", "type": "datetime-local"},
        ),
    )
    fecha_fin = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(
            format="%Y-%m-%dT%H:%M",
            attrs={"class": "form-control", "type": "datetime-local"},
        ),
    )

    def clean(self):
        datos = super().clean()
        inicio, fin = datos.get("fecha_inicio"), datos.get("fecha_fin")
        if inicio and fin and fin <= inicio:
            self.add_error("fecha_fin", "La fecha de cierre debe ser posterior al inicio")
        return datos


class PreguntaForm(ValidatedForm):
    texto = forms.CharField(max_length=300, widget=forms.TextInput(attrs={"class": "form-control"}))
    tipo = forms.ChoiceField(
        choices=[(tipo.value, tipo.value.replace("_", " ").title()) for tipo in TipoPregunta],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    obligatoria = forms.BooleanField(required=False)
    opciones = forms.CharField(
        required=False,
        help_text="Para preguntas de selección, escribe una opción por línea (mínimo dos).",
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 4}),
    )

    def clean(self):
        datos = super().clean()
        tipo = datos.get("tipo")
        opciones = [opcion.strip() for opcion in (datos.get("opciones") or "").splitlines() if opcion.strip()]
        if tipo == TipoPregunta.TEXTO.value and opciones:
            self.add_error("opciones", "Las preguntas de texto no admiten opciones")
        elif tipo in (TipoPregunta.OPCION_UNICA.value, TipoPregunta.OPCION_MULTIPLE.value):
            if len(opciones) < 2:
                self.add_error("opciones", "Agrega al menos dos opciones")
            if len(opciones) > 20:
                self.add_error("opciones", "No se permiten más de 20 opciones")
        if len({opcion.casefold() for opcion in opciones}) != len(opciones):
            self.add_error("opciones", "No repitas opciones")
        if any(len(opcion) > 160 for opcion in opciones):
            self.add_error("opciones", "Cada opción admite hasta 160 caracteres")
        datos["opciones_lista"] = opciones
        return datos


class RespuestaEncuestaForm(ValidatedForm):
    def __init__(self, *args, preguntas, **kwargs):
        super().__init__(*args, **kwargs)
        self.preguntas = tuple(preguntas)
        for pregunta in self.preguntas:
            nombre = f"pregunta_{pregunta.id}"
            if pregunta.tipo == TipoPregunta.TEXTO:
                campo = forms.CharField(
                    required=pregunta.obligatoria,
                    max_length=2000,
                    widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}),
                )
            elif pregunta.tipo == TipoPregunta.OPCION_UNICA:
                opciones = [(opcion.id, opcion.texto) for opcion in pregunta.opciones]
                if not pregunta.obligatoria:
                    opciones.insert(0, ("", "Sin respuesta"))
                campo = forms.ChoiceField(
                    required=pregunta.obligatoria,
                    choices=opciones,
                    widget=forms.RadioSelect,
                )
            else:
                campo = forms.MultipleChoiceField(
                    required=pregunta.obligatoria,
                    choices=[(opcion.id, opcion.texto) for opcion in pregunta.opciones],
                    widget=forms.CheckboxSelectMultiple,
                )
            campo.label = pregunta.texto
            self.fields[nombre] = campo

    def respuestas(self):
        resultado = {}
        for pregunta in self.preguntas:
            valor = self.cleaned_data.get(f"pregunta_{pregunta.id}")
            if pregunta.tipo == TipoPregunta.TEXTO:
                resultado[str(pregunta.id)] = {"texto": valor or "", "opciones": []}
            elif pregunta.tipo == TipoPregunta.OPCION_UNICA:
                resultado[str(pregunta.id)] = {
                    "texto": "",
                    "opciones": [valor] if valor else [],
                }
            else:
                resultado[str(pregunta.id)] = {"texto": "", "opciones": valor or []}
        return resultado
