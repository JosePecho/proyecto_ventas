from django.conf import settings
from django.db import models

from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta


class EncuestaModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    estado = models.CharField(
        max_length=12,
        choices=[(estado.value, estado.value.title()) for estado in EstadoEncuesta],
        default=EstadoEncuesta.BORRADOR.value,
        db_index=True,
    )
    fecha_inicio = models.DateTimeField(null=True, blank=True)
    fecha_fin = models.DateTimeField(null=True, blank=True)
    creador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "surveys_encuesta"
        ordering = ["-fecha_creacion"]

    def __str__(self) -> str:
        return self.titulo


class PreguntaModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    encuesta = models.ForeignKey(EncuestaModel, on_delete=models.CASCADE, related_name="preguntas")
    texto = models.CharField(max_length=300)
    tipo = models.CharField(
        max_length=20,
        choices=[(tipo.value, tipo.value.replace("_", " ").title()) for tipo in TipoPregunta],
    )
    obligatoria = models.BooleanField(default=False)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "surveys_pregunta"
        ordering = ["orden", "id"]
        constraints = [
            models.UniqueConstraint(fields=["encuesta", "orden"], name="surv_question_order_uniq"),
        ]

    def __str__(self) -> str:
        return self.texto


class OpcionPreguntaModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    pregunta = models.ForeignKey(PreguntaModel, on_delete=models.CASCADE, related_name="opciones")
    texto = models.CharField(max_length=160)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "surveys_opcion"
        ordering = ["orden", "id"]
        constraints = [
            models.UniqueConstraint(fields=["pregunta", "orden"], name="surv_option_order_uniq"),
            models.UniqueConstraint(fields=["pregunta", "texto"], name="surv_option_text_uniq"),
        ]

    def __str__(self) -> str:
        return self.texto


class RespuestaEncuestaModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    encuesta = models.ForeignKey(EncuestaModel, on_delete=models.PROTECT, related_name="respuestas")
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    enviada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "surveys_respuesta"
        constraints = [
            models.UniqueConstraint(fields=["encuesta", "usuario"], name="surv_survey_user_uniq"),
        ]
        indexes = [models.Index(fields=["encuesta", "enviada_en"], name="surv_response_date_idx")]


class RespuestaPreguntaModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    respuesta = models.ForeignKey(
        RespuestaEncuestaModel, on_delete=models.CASCADE, related_name="respuestas_pregunta"
    )
    pregunta = models.ForeignKey(PreguntaModel, on_delete=models.PROTECT)
    texto = models.TextField(blank=True)

    class Meta:
        db_table = "surveys_respuesta_pregunta"
        constraints = [
            models.UniqueConstraint(fields=["respuesta", "pregunta"], name="surv_answer_question_uniq"),
        ]


class SeleccionOpcionModel(models.Model):
    respuesta_pregunta = models.ForeignKey(
        RespuestaPreguntaModel, on_delete=models.CASCADE, related_name="opciones_seleccionadas"
    )
    opcion = models.ForeignKey(OpcionPreguntaModel, on_delete=models.PROTECT)

    class Meta:
        db_table = "surveys_seleccion_opcion"
        constraints = [
            models.UniqueConstraint(
                fields=["respuesta_pregunta", "opcion"], name="surv_selected_option_uniq"
            ),
        ]
