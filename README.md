Proyecto de juego para crear el juego 'Toque y Fama', que me enseño mi ex.

## Cómo jugar

```bash
python3 toque_y_fama.py
```

### Reglas

1. Tú y la computadora eligen un número de **5 dígitos** (0-9, sin repetir).
2. Por turnos, intentan adivinar el número del otro.
3. Después de cada intento recibes pistas:
   - **Fama** = dígito correcto en la posición correcta.
   - **Toque** = dígito correcto pero en posición incorrecta.
4. ¡Gana quien adivine primero!

### Ejemplo

Si el número secreto es `13579` y adivinas `15238`:

- `1` está en posición correcta → **1 Fama**
- `5` y `3` están en el número pero en posición incorrecta → **2 Toques**
- Resultado: `1 Fama, 2 Toques`

### Requisitos

- Python 3.6+
- Sin dependencias externas
