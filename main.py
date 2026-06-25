from tests.validarCamposRegistro import ejecutar_prueba_campos_registro_vacios
from tests.validarContrasenasRegistro import ejecutar_prueba_contrasenas_no_coinciden
from tests.persistenciaCarrito import ejecutar_prueba_persistencia_carrito
from tests.validarCantidadCarrito import ejecutar_prueba_cantidad_carrito
from tests.validarRedireccion import ejecutar_prueba_redireccion_forzada
from tests.busquedaInvalida import ejecutar_prueba_busqueda_invalida
from tests.validarEnlaceOlvidoContrasena import ejecutar_prueba_enlace_olvido_contrasena
from tests.validarMenuMovil import ejecutar_prueba_menu_movil
from integraciones.integracionMantis import obtener_proyectos_mantis, enviar_resultado_mantis

def main():
    # Verificar conectividad con MantisBT antes de empezar
    obtener_proyectos_mantis()

    # Registro de todas las pruebas: (nombre para el reporte, función a ejecutar)
    pruebas = [
        ("Registro con Campos Vacíos", ejecutar_prueba_campos_registro_vacios),
        ("Registro con Contraseñas No Coincidentes", ejecutar_prueba_contrasenas_no_coinciden),
        ("Persistencia del Carrito", ejecutar_prueba_persistencia_carrito),
        ("Validación de Cantidad en Carrito", ejecutar_prueba_cantidad_carrito),
        ("Redirección Forzada a Login", ejecutar_prueba_redireccion_forzada),
        ("Búsqueda con Término Inválido", ejecutar_prueba_busqueda_invalida),
        ("Enlace de Olvido de Contraseña", ejecutar_prueba_enlace_olvido_contrasena),
        ("Validación de Menú Móvil", ejecutar_prueba_menu_movil),
    ]

    resultados_exitosos = 0

    for nombre_prueba, funcion_prueba in pruebas:
        print(f"--- Ejecutando: {nombre_prueba} ---")
        try:
            # Cada función retorna (bool_exito, mensaje, detalle_pasos)
            retorno = funcion_prueba()
            exito, mensaje, detalle = retorno[0], retorno[1], retorno[2]

            resultado_str = "EXITOSA" if exito else "FALLIDA"
            if exito:
                resultados_exitosos += 1
        except Exception as e:
            exito = False
            resultado_str = "FALLIDA (Error Inesperado)"
            mensaje = f"La prueba no pudo completarse: {e}"
            detalle = str(e)

        print(f"Resultado: {resultado_str}\n")

        # Enviar una incidencia individual a Mantis por cada prueba ejecutada
        nombre_screenshot = f"Evidencia_{nombre_prueba.replace(' ', '_')}.png"
        titulo_prueba = f"Prueba: {nombre_prueba} - {resultado_str}"
        codigo, respuesta = enviar_resultado_mantis(titulo_prueba, mensaje, detalle, screenshots=[nombre_screenshot])
        print(f"Mantis respondió ({nombre_prueba}): {codigo}\n")

    mensaje_final = f"Resumen final: {resultados_exitosos}/{len(pruebas)} pruebas exitosas."
    print(f"\n--- REPORTE FINAL ---\n{mensaje_final}")

if __name__ == "__main__":
    main()
