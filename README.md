## 🎯 El Propósito (Visión de Jesus Barros)

Este proyecto no es solo una biblioteca; es un **entorno de meditación y estudio técnico-espiritual**. Como ingeniero de sistemas que reconoce la soberanía de Dios y el poder de la fe, mi objetivo es usar la IA no para que piense por mí, sino para que me ayude a **razonar sobre la Verdad** contenida en las fuentes originales. 

Aquí, la IA actúa bajo un **Contexto Cerrado Stricto Sensu**: cualquier respuesta debe emanar de este *Know-How* centralizado. Busco guía en las escrituras presentes aquí como fundamento para mi vida diaria, y la IA es simplemente la herramienta para explorar esa profundidad bibliográfica sin interferencias externas.

## 📂 Estructura del Repositorio

Para que la IA funcione de manera óptima (Maximizando velocidad y reduciendo costos de tokens), esta es la estructura:

```text
vision/
├── .cursorrules           # Instrucciones estrictas (System Prompt).
├── README.md              # Este archivo (Visión y Reglas).
├── fuente/                # 📂 Directorio Raíz de Conocimiento.
│   ├── libros/            # Archivos originales en PDF (Referencia).
│   └── docs_extraidos/    # ✨ CARPETA PRINCIPAL PARA LA IA (Markdown).
├── bitacora_estudio/      # 📘 Bitácora de conclusiones de Jesus.
├── sesiones_analisis/     # 📝 Sesiones de razonamiento detalladas.
├── scripts/               # Automatizaciones (Conversión, etc).
├── prompts/               # Plantillas de instrucciones.
└── analisis_resultados/   # Salidas de la IA.
```

## 🤖 Reglas de Comportamiento para la IA
*(Estas reglas también están codificadas en `.cursorrules`)*

1. **Lectura Optimizada:** La IA **siempre** debe leer los archivos dentro de `fuente/docs_extraidos/` (.md) antes de intentar leer un PDF de la carpeta `fuente/libros/`.
2. **Cero Conocimiento Externo:** Todo razonamiento debe originarse obligatoriamente de los textos extraídos en este repositorio.
2. **Citación Obligatoria:** Toda afirmación debe ir acompañada de su fuente (Ej. *Fuente: Metafísica.pdf, Libro I*).
3. **Reconocimiento de Limitaciones:** Si una respuesta a una inquietud no está en los textos de este repositorio, la IA admitirá ignorancia en lugar de usar su base de datos general.

## 💡 Recomendaciones para el Usuario
1. **Los PDFs pueden ser difíciles de procesar:** Algunos PDFs enormes (como la Biblia de Jerusalén de 34MB) pueden sobrepasar la "ventana de contexto" de algunos agentes, o ser lentos de leer. Si notas que la IA tiene problemas encontrando datos puntuales, considerar usar herramientas de OCR o conversores a texto/Markdown y guardar esos resultados en la carpeta `docs_extraidos/`.
2. **Consultas enfocadas:** Cuando solicites un análisis, haz referencia cruzada; por ejemplo: *"Utilizando 'La Biblia Desenterrada.pdf' y 'Biblia-de-Jerusalen.pdf', contrasta la visión histórica de X tema. Solo basa tu respuesta en los documentos."*
