# InstAlert — Project Report

Repositorio de documentación de InstAlert. El informe reúne la investigación, los requisitos, el diseño, la implementación y la validación del proyecto.

## Documentación

- [Portada](docs/01-cover.md)
- [Registro de versiones del informe](docs/02-version-history.md)
- [Project Report Collaboration Insights](docs/03-collaboration-insights.md)
- [Contenido](docs/04-table-of-contents.md)
- [Student Outcome](docs/05-student-outcome.md)
- [Capítulo I: Introducción](docs/06-introduction.md)
- [Capítulo II: Requirements Elicitation & Analysis](docs/07-requirements-elicitation-and-analysis.md)
- [Capítulo III: Requirements Specification](docs/08-requirements-specification.md)
- [Capítulo IV: Product Design](docs/09-product-design.md)
- [Capítulo V: Product Implementation, Validation & Deployment](docs/10-product-implementation-validation-and-deployment.md)
- [Conclusiones](docs/11-conclusions.md)
- [Bibliografía](docs/12-references.md)
- [Anexos](docs/13-annexes.md)

## Exportar a PDF con Pandoc

La configuración final está en `master.yaml`. Incluye el índice con páginas y
enlaces funcionales, numeración al pie, imágenes, tablas con anchos ajustados y
saltos entre anexos. El índice se imprime en negro y los enlaces del contenido en azul.

Después de instalar las herramientas y configurar sus rutas según
[las instrucciones de exportación](config/EXPORTACION.md), ejecutar desde la raíz:

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

El PDF final se guarda en `build/InstAlert-Informe-Trabajo-Final.pdf`. No requiere
imprimir desde Chrome. El script genera copias de impresión y conserva los
Markdown originales de `docs/`. Las 48 imágenes externas de esta versión están
guardadas en `assets/export-media/` con hashes de verificación, para evitar fallos
del alojamiento externo.

Las dependencias están fijadas en `config/requirements.txt`. Las rutas particulares
de cada equipo se configuran en `config/runtime.local.json`, que se excluye de Git.
Los resultados se registran en `build/verification.json` y `build/image-manifest.json`.