# Cómo contribuir

Gracias por sumarte. Este repo reúne skills para Claude en español, para quienes venden y distribuyen en varios países.

## Qué se acepta
- Mejoras a los skills existentes (claridad, errores, casos que faltan).
- Skills nuevos para comercio exterior: aduanas, cobranzas, lanzamiento de productos, atención a distribuidores, marketing local.
- Ejemplos de uso anonimizados en `examples/`.
- Correcciones de español neutro o regional.

## Qué no
Datos de clientes, precios reales, contratos, nombres de personas o empresas que no sean públicos.

## Cómo
1. Abrí un issue contando qué querés agregar, o tomá uno marcado `good first issue`.
2. Creá una carpeta `skills/<nombre-en-minusculas-con-guiones>/` con un `SKILL.md`.
3. El `SKILL.md` empieza con un bloque de metadatos con `name` (igual al nombre de la carpeta) y `description` (cuándo usarlo, en una frase).
4. Corré `python3 scripts/validate.py`. El mismo chequeo corre en cada pull request.
5. Mandá el pull request con una descripción corta de qué resuelve.

## Estilo
Instrucciones directas, en español latinoamericano, sin relleno. Un skill debe poder leerse en dos minutos.
