# Conclusiones

Al finalizar el ciclo de desarrollo y validación de la solución Veyra, el equipo ha llegado a las siguientes conclusiones, contrastando los resultados obtenidos con los planteamientos iniciales del proceso Lean UX:

**1. Validación de Problem Statements y Supuestos (Assumptions):**

La investigación y las entrevistas de validación respaldaron la necesidad de mejorar la comunicación y consulta de información sobre incidentes en establecimientos comerciales. Los administradores y el personal operativo consultados reconocieron la utilidad de reunir alertas, reportes, mapas y contactos de emergencia en una misma plataforma.

Estos resultados apoyan los supuestos relacionados con la centralización de información y la coordinación entre usuarios. La entrega final permite realizar esos recorridos mediante cuentas propias y datos persistidos. 

**2. Contrastación de Hipótesis (Hypothesis Statements):**

- **Reportes por tipo de incidente:** se implementó el registro de situaciones diferenciadas, conservando su clasificación y detalles mediante la API. Las entrevistas aportaron observaciones sobre la comprensión del recorrido.
- **Mapa de calor geolocalizado:** la aplicación presenta incidentes, comercios y zonas clasificadas según la concentración de registros. Esto permite consultar el entorno y relacionar los reportes con su ubicación. La utilidad percibida fue respaldada cualitativamente.
- **Notificaciones automáticas:** se implementaron avisos cercanos según preferencias y radio, navegación desde la notificación hacia el mapa y correos mediante Brevo. Las evidencias muestran recepción de avisos y correos.
- **Complementación posterior de reportes:** el sistema permite resolver una alerta de pánico y completar después sus detalles, conservando la diferencia entre el fin de la emergencia y la finalización del reporte.

**3. Cumplimiento de Criterios de Éxito:**

En el ámbito funcional y técnico, la entrega final integra frontend, servicios REST y persistencia relacional. Se incorporaron autenticación y autorización, registro administrativo, gestión de un único comercio por administrador, incorporación de empleados mediante invitaciones y control de acceso según membresía y suscripción.

Las evidencias documentan la contratación verificada mediante PayPal Sandbox, el envío de correos, la consulta de notificaciones, los indicadores administrativos y operativos y el despliegue de los componentes en Render, Firebase y Aiven. El trabajo por bounded contexts, ramas y versiones permitió mantener trazabilidad de los aportes e integrar las funcionalidades desarrolladas.

Estos resultados acreditan el funcionamiento de los recorridos documentados y el avance respecto de los objetivos de implementación. 