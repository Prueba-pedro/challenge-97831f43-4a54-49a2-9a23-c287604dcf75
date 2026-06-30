# Desarrollo de un programa simple en Python

El objetivo de este reto es que los pragmáticos comprendan y apliquen los conceptos básicos de programación en Python. El dominio elegido es la banca, donde se necesita desarrollar un programa que calcule el interés simple de un préstamo. Los actores involucrados son el 'cliente', el'sistema de préstamos' y el'motor de cálculo de intereses'. El programa debe manejar correctamente la validación de entradas (monto del préstamo y tasa de interés) y calcular el interés generado en un período determinado. Los umbrales numéricos del dominio incluyen un monto máximo de préstamo de $100,000 y una tasa de interés máxima del 20%. La razón de negocio es proporcionar a los clientes una herramienta para estimar el costo de sus préstamos.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | Python |
| **Nivel** | trainee-l1 |
| **Tipo** | practical |
| **Tiempo estimado** | 2 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Obtener el proyecto base funcional enviando el Código Base a un asistente de IA, que lo analizará, corregirá errores y generará un ZIP listo para usar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Asegúrate de tener instalado para ejecutar el proyecto: Un IDE o editor de código.
- Copia todo el contenido del campo **Código Base** de este reto — incluyendo el texto de instrucciones que aparece al inicio.
- Abre un asistente de IA (Claude en claude.ai, ChatGPT o Gemini — se recomienda Claude), pega el contenido copiado en el chat y envíalo.
- El asistente analizará los archivos, corregirá errores y generará un archivo ZIP descargable. Descárgalo y extráelo en la carpeta donde quieras trabajar.
- Verifica que el proyecto arranca sin errores.

**Entregable:** El proyecto compila/arranca sin errores.

<details>
<summary>Pistas de conocimiento</summary>

- Copia el Código Base completo incluyendo el texto de instrucciones al inicio — esas instrucciones le indican al asistente exactamente qué hacer con los archivos.
- Si el asistente no genera el ZIP automáticamente al terminar el análisis, escríbele: "genera el ZIP ahora".
- Si el proyecto tiene errores al arrancar, comparte el mensaje de error con el mismo asistente para que lo corrija.

</details>

### Fase 1: Definición del problema y validación de entradas

**Objetivo:** Establecer los requisitos del programa y validar las entradas del usuario.

**Tiempo estimado:** 45 minutos

**Instrucciones:**

- Identificar y describir los actores y las interacciones en el dominio de la banca.
- Definir las reglas de validación para el monto del préstamo y la tasa de interés.
- Crear un programa que solicite al usuario el monto del préstamo y la tasa de interés, validando que el monto esté entre $1 y $100,000 y la tasa de interés entre 0% y 20%.

**Entregable:** Programa que solicita y valida las entradas del usuario.

<details>
<summary>Pistas de conocimiento</summary>

- Considera cómo manejar entradas inválidas y proporcionar retroalimentación al usuario.
- Piensa en los posibles edge cases y cómo el programa debe responder a ellos.

</details>

### Fase 2: Cálculo del interés simple

**Objetivo:** Implementar la lógica para calcular el interés simple de un préstamo.

**Tiempo estimado:** 45 minutos

**Instrucciones:**

- Desarrollar la fórmula para calcular el interés simple: Interés = Monto del préstamo * Tasa de interés * Tiempo.
- Asegurar que el programa calcule correctamente el interés simple para diferentes montos y tasas de interés.
- Mostrar el resultado del cálculo al usuario.

**Entregable:** Programa que calcula y muestra el interés simple de un préstamo.

<details>
<summary>Pistas de conocimiento</summary>

- Recuerda que la tasa de interés debe estar en formato decimal para el cálculo.
- Piensa en cómo manejar diferentes períodos de tiempo para el cálculo del interés.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es el interés simple y cómo se calcula?
- **paraQueSirve**: ¿Para qué sirve validar las entradas del usuario en el programa?
- **comoSeUsa**: ¿Cómo se usa la fórmula del interés simple en el programa?
- **erroresComunes**: ¿Cuáles son los errores comunes al calcular el interés simple y cómo los maneja el programa?

## Criterios de Evaluacion

- Validar correctamente las entradas del usuario.
- Calcular correctamente el interés simple.
- Manejar correctamente los errores y edge cases.

---

*Reto generado automaticamente por Challenge Generator - Pragma*
