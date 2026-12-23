# Diagramas de esfuerzos por barra: lista de caso (estado o combinacion) y lista de esfuerzo (N, Vy, Vz, T, My, Mz).
# ALTURA_ESFUERZO: fraccion de la dimension del modelo que mide el mayor valor de cada esfuerzo (0.15 = 15 %).
# No vuelve a resolver el analisis ni cambia el Excel de resultados (BARRAS guarda los extremos sin escalar).
ALTURA_ESFUERZO = 0.15

import analisis_opensees as AO
if dib is None or 'casos' not in globals():
    print('Ejecute primero el bloque 9 (analisis).')
else:
    AO.figura_esfuerzos(dib, casos, id_de_indice, altura=ALTURA_ESFUERZO).show(renderer='iframe')
