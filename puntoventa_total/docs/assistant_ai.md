# Asistente IA

El asistente genera respuestas mediante Google Gemini y usa una guía estática de módulos filtrada por el rol autenticado. No consulta la base de datos, no ejecuta operaciones y no guarda el historial en el servidor. Cada pregunta y hasta seis mensajes recientes se envían al proveedor; no incluyas contraseñas, datos personales, sensibles, confidenciales ni información de ventas.

## Configuración

Configura estas variables en el entorno del servidor, o localmente en el `.env` ignorado por Git:

```text
GEMINI_API_KEY=clave-de-Google-AI-Studio
GEMINI_MODEL=gemini-3.5-flash-lite
```

La clave debe mantenerse en el servidor y no debe copiarse a JavaScript, plantillas versionadas, capturas ni logs. Si no está configurada, el endpoint devuelve un error explícito y no presenta una respuesta simulada.

## Privacidad y límites

- Solo se aceptan consultas de usuarios autenticados y con un rol válido en la sesión.
- El contenido de ayuda se filtra con la política de permisos existente.
- El endpoint aplica CSRF, limita preguntas a 1.200 caracteres y a 10 solicitudes por minuto por usuario.
- Las respuestas se insertan como texto, no como HTML.
- El nivel gratuito de Gemini ofrece acceso limitado a ciertos modelos y cuotas; los límites cambian según proyecto/modelo. No se debe asumir que es ilimitado ni activar facturación sin revisar el proyecto.
- Según los términos de Google para el servicio no pagado, el contenido enviado y las respuestas pueden usarse para mejorar productos y ser revisados por personas. Usa el asistente solo para consultas genéricas sobre el sistema y nunca envíes información sensible, confidencial o personal.
- La integración OpenAI anterior se conserva temporalmente, pero no está seleccionada ni hay fallback automático; el proveedor activo es Gemini.
- Revisa las condiciones y límites vigentes antes de habilitarlo:
  - https://ai.google.dev/gemini-api/docs/pricing
  - https://ai.google.dev/gemini-api/docs/rate-limits
  - https://ai.google.dev/gemini-api/terms
