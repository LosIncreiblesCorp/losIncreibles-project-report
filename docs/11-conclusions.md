# Conclusions and Recommendations

## Conclusiones

- **Problema y solución propuesta.** InstAlert aborda la comunicación dispersa de incidentes de seguridad entre establecimientos comerciales. Las entrevistas de validación documentadas respaldan la utilidad percibida de reunir reportes, alertas, mapas y contactos de emergencia en una plataforma. Estos resultados apoyan la pertinencia de la propuesta frente a los Problem Statements; no demuestran una reducción de delitos ni una mejora medida en los tiempos de respuesta.

- **Supuestos sobre los segmentos objetivo.** Los administradores valoraron la consulta de información y la gestión del personal, mientras que los participantes del segmento operativo destacaron las alertas y los contactos de emergencia. Las dificultades descritas para comprender la emisión de alertas y localizar configuraciones muestran que la facilidad de uso requiere mejoras. La validación aporta respaldo cualitativo a los assumptions sobre utilidad y coordinación, pero no confirma todavía la adopción sostenida ni la disposición efectiva de pago.

- **Hipótesis sobre clasificación de incidentes.** Se implementó el registro de reportes diferenciados por tipo, con información persistida mediante la API. Sin embargo, los resultados documentados no presentan una medición consolidada del porcentaje de participantes que clasificó correctamente un incidente. Por ello, permanece pendiente contrastar el criterio de éxito de al menos 80 % establecido en Lean UX.

- **Hipótesis sobre el mapa geolocalizado.** Los comentarios de validación respaldan la utilidad percibida del mapa para consultar incidentes del entorno comercial. La implementación permite realizar esa consulta, pero las entrevistas no acreditan que al menos la mitad de los administradores lo utilice semanalmente. Esta hipótesis requiere seguimiento durante un piloto.

- **Hipótesis sobre notificaciones.** Las evidencias funcionales documentan avisos dentro de la aplicación y envío de correos. Esto acredita los recorridos mostrados, pero no permite confirmar una mediana de disponibilidad inferior a un minuto ni una reducción de al menos 50 % frente a los canales actuales, porque falta medir la línea base y comparar los tiempos en condiciones equivalentes.

- **Hipótesis sobre complementación de reportes.** La solución permite resolver una alerta de pánico y completar posteriormente sus detalles, diferenciando el fin de la emergencia de la finalización del reporte. Se acredita la disponibilidad del recorrido, pero queda pendiente medir si aumenta la proporción de reportes completados después de su registro inicial.

- **Resultados técnicos y criterios de éxito.** La entrega integra aplicación web, API y persistencia relacional, junto con autenticación, gestión de comercios, personal, reportes y notificaciones. Estos resultados representan avances funcionales del producto. Los objetivos de uso semanal, retención al día 90 y cobertura de costos mediante suscripciones siguen pendientes de validación con usuarios durante un piloto; las operaciones de prueba en PayPal Sandbox no demuestran ingresos reales.

## Recomendaciones

- **Priorizar mejoras de experiencia de usuario.** Incorporar al roadmap la explicación de los permisos de cada rol, la orientación para emitir alertas y la ubicación de las configuraciones. Revisar también los mensajes de invitación, las preferencias de notificación y la claridad del dashboard a partir de los comentarios registrados.

- **Ejecutar un piloto en una zona delimitada.** Incluir administradores y personal operativo, definir el consentimiento y los mecanismos de protección de datos, y registrar el uso durante un periodo suficiente para evaluar adopción y retención hasta el día 90.

- **Medir los criterios de Lean UX.** Registrar aciertos de clasificación, consultas semanales del mapa, tiempos de disponibilidad de alertas y proporción de reportes complementados. Establecer una línea base de los canales actuales y criterios de comparación antes de concluir que las hipótesis se cumplen.

- **Reforzar la confianza y la protección de datos.** Revisar permisos por rol, tratamiento de ubicación e identidad del reportante y presentación de reportes corroborados y no corroborados. Evaluar mediante nuevas validaciones si estas medidas reducen las dudas de los participantes.

- **Completar la preparación comercial y operativa.** Verificar los flujos de pagos y webhooks que permanezcan pendientes, así como monitoreo, recuperación ante fallos y costos de operación. Contrastar la viabilidad de las suscripciones con pagos y uso reales durante el piloto.

- **Evaluar futuras integraciones.** Analizar la incorporación de información de contacto de Policía, Bomberos y serenazgo solicitada en las entrevistas. Cualquier coordinación o integración institucional deberá validarse con las entidades correspondientes antes de anunciarla como disponible.
