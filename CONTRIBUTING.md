# Contribuciones a Tirrex RPR

## Código de conducta

Este proyecto se compromete a proporcionar un entorno acogedor y diverso. Esperamos que todos los colaboradores:

- Traten a otros con respeto
- Acepten crítica constructiva
- Se enfoquen en lo mejor para la comunidad
- Muestren empatía hacia otros miembros

## Cómo contribuir

### 1. Fork y clonar

```bash
git clone https://github.com/tuusuario/Tirrex-RPR-
cd Tirrex-RPR-
git checkout -b feature/tu-caracteristica
```

### 2. Crear rama de feature

```bash
git checkout -b feature/tu-feature
# o para bugfixes:
git checkout -b bugfix/descripcion-del-bug
```

### 3. Hacer cambios

- Sigue el estilo de código PEP 8
- Escribe tests para nuevas funcionalidades
- Documenta cambios significativos

### 4. Commit y push

```bash
git add .
git commit -m "type: descripción clara del cambio"
git push origin feature/tu-caracteristica
```

#### Tipos de commit recomendados:

- `feat:` Nueva funcionalidad
- `fix:` Corrección de bug
- `docs:` Cambios en documentación
- `style:` Formato, sin cambios lógicos
- `refactor:` Refactorización sin cambios funcionales
- `perf:` Mejoras de rendimiento
- `test:` Agregar o actualizar tests

### 5. Pull Request

- Abre un PR con descripción clara
- Referencia issues relacionados
- Asegúrate que pasen todos los tests
- Espera revisión de maintainers

## Directrices de código

### Python

```python
# Buen ejemplo
def process_module(module: Module) -> Dict[str, Any]:
    """Procesa un módulo del sistema.
    
    Args:
        module: Módulo a procesar
    
    Returns:
        Diccionario con resultados del procesamiento
    """
    # Implementación
    pass
```

### Testing

Todo código nuevo debe incluir tests:

```bash
pytest tests/ -v --cov
```

## Reportar bugs

Abre un issue con:
- Descripción clara del problema
- Pasos para reproducir
- Comportamiento esperado vs actual
- Versión de Tirrex RPR y entorno

## Solicitar features

Abre un issue con etiqueta `enhancement` describiendo:
- Caso de uso
- Implementación propuesta (opcional)
- Beneficios esperados

## Licencia

Todas las contribuciones se aceptan bajo Tirrex RPR License v1.0.
