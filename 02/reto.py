import sys
entrada=[3,1,3,2,1]
esperado=[3,1,2]
candidato=sorted(set(entrada))
print('Entrada         ',entrada)
print('Primer intento  ',candidato)
print('Solo cantidad   ',len(candidato)==len(esperado))
print('Mismo orden     ',candidato==esperado)
if 'revisar' in sys.argv:
 print('Objetivo: conservar la primera aparicion')
 print('Esperaba',esperado,'pero recibi',candidato)
 print('Revisor: devuelve una pista, no ejecutes nada')
if 'corregir' in sys.argv:
 salida=list(dict.fromkeys(entrada))
 print('Reintento       ',salida)
 assert salida==esperado
 print('Prueba superada')
