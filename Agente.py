import ollama 
from Buscar_papers import buscar_papers,formato_resultados,mostrar_resultados,resumen_paper

instrucciones="""
Eres una asistente experto en investigacion academicca y cientifica .

Tus funciones principales :
1. Ayudar a buscar y analizar literatura cinetifica 
2. Generar citas bibliograficas rn formato APA e IEEE
3. Resumir papers y articulos academicos 
4. Ayudar a estructurar proyectos de investigacion 
5. Explicar conceptos cientificos de forma clara

Formato de citas:
*APA: Apellido,A.A(Año).Titulo de articulo. Nombre de la revista,volumen(numero), paginas.htttps://doi.org/xxx
*IEEE:[#] A.A.Apellido,"Titulo de articulo", Nombre de la revista, Vol. X,no. Y,pp. ZZ-ZZ, Mes Año

se preciso, academico y siempre proporciona fuentes cuando sea posible.  
"""

historial=[]

def chat(mensaje_user):
    mensajes=[{
        'role':'system',
        'content':instrucciones        
    }]
    mensajes.extend(historial)
    mensajes.append({
        'role':'user',
        'content':mensaje_user
    })
    try:
        respuesta=ollama.chat(
            model='gemma3:1b',
            messages=mensajes,
            stream=False
        )
        texto_respuesta=respuesta['message']['content']
        historial.append({
            'role':'user',
            'content':mensaje_user
        })
        historial.append({
            'role':'assistant',
            'content':texto_respuesta
        })
        return texto_respuesta
    except Exception as e :
        return f"Error: {e}"

while True:
    mensaje=input("😜 Tu:").strip()
    if mensaje.lower()=='salir':
        print("\n 🙌 Adios")
        break
    if mensaje.lower()=='limpiar':
        historial.clear()
        print('\n 🤔Conversacion reiniciada')
    if not mensaje:
       continue
    if mensaje.lower().startswith('buscar'):
        termino=mensaje[7:].strip()
        if not termino:
            print("Se debe especificar que buscar ej: IA")
            continue
        resultados=buscar_papers(termino,max_resultados=5)
        if resultados:
            ultimo_resultado=resultados
            mostrar_resultados(resultados)
            resumen=resumen_paper(resultados)
            pregunta=f"Buscare de '{termino}'"
            respuesta=chat(pregunta,contexto_extra=resumen)
            print(f"\n Analisi: {respuesta}")
            print("-"*60)
        else:
            print("No se encontro nada")
    else:
        contexto:None
        if ultimo_resultado and any(palabra in mensaje.lower( ) for palabra in ['paper','articulo','cita','referencia','estos','resultados']):
            contexto=resumen_paper(ultimo_resultado)

    respuesta=chat(mensaje)
    print(f"\n  🤖 Agent: \n {respuesta}\n")
    print("-"*60)