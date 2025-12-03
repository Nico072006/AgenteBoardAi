from scholarly import scholarly
import time

def buscar_papers(consulta,max_resultados=5):
    """
    Buscar papers academicos en Google Scholar 
    Args:
        consulta(str):Terminp de busqueda (ej:"machine learning")
        max_resultados (int):Numero maximo de resultados a devolver 

    Returns:
        list:Lista de diccionarios con informacion de papers

    """
    print(f"\n Buscando")
    print(f" 🏃🏃‍♀️‍➡️Puede Tardar")

    resultados=[]
    try:
        busqueda=scholarly.search_pubs(consulta)
        for i in range(max_resultados):
            try:
                paper=next(busqueda)
                info_paper={
                    'titulo':paper.get('bib',{}).get('title','Sin Titulo'),
                    'autores':paper.get('bib',{}).get('author','Sin Author'),
                    'año':paper.get('bib',{}).get('pub_year','Sin Año'),
                    'revista':paper.get('bib',{}).get('venue','Sin Nombre'),
                    'resumen':paper.get('bib',{}).get('abstract','Sin Resumen'),
                    'citacion':paper.get('bib',{}).get('citations',0),
                    'url':paper.get('pub_url',paper.get('aprint_url','Sin titulo')),

                }
                resultados.append(info_paper)
                time.sleep(1)
            except StopIteration:
                print(f"\n Solo se obtuvieron {len(resultados)}")
                break 
            except Exception as e:
                print(f"Error {e}")
                continue
        print(f"\n Busqueda completa")
        return resultados
    except Exception as e:
        print(f"Error {e}")
        return[]
def formato_resultados(paper,numero):
    """
    Formatea la informacion de un paper para mostrarla mas bonito 
    Args:
        paper(dict):Diccionario con la info del paper
        numero(int):Numero del paper en la lista 

    Returns:
        str:Texto formateado 
    """
    if isintance(paper['autores'], list):
        autores:','.join(paper['autores'])
    else:
        autores=paper['autores']

    resumen=paper['resumen']
    if len(resumen)>300:
        resumen=resumen[:300]+"..."
    texto=f"""
    {'-'*60}
    PAPER #{numero}
    {'-'*60}
    TITULO:{paper ['titulo']}
    {'-'*60}
    Autor:{autores}
    {'-'*60}
    Revista:{paper ['revista']}
    {'-'*60}
    Resumen:
    {resumen}
    {'-'*60}
    URL:{paper ['url']}

    """
    return texto

def mostrar_resultados(resultados):
    """
    Muestra todos los resultados de forma organizada 
    Args:
        resultados (list):Lista de papers encontrados 
    """
    if not resultados:
        print("No hay resultados")
        return
    print(f"Resultados")
    for i, paper in enumerate(resultados,1):
        print(formato_resultados(paper,i))

def resumen_paper(resultados):
    """
    Crear un resumen texto de todos los papers ara pasarlo al agente
    Args:
        resultados (list): Lista de papers 
    Returns:
        str:Resumen en texto de todos los papers 
    """
    if not resultados:
        return "No se encuentran los papers"
    resumen_texto=f"Se Encuentran {len(resultados)}"
    for i,paper in enumerate(resultados,1):
        autores=','.join(paper['autores'])if isinstance(paper['autores'].list)else paper['autores']
        resumen_texto+=f"""
        Paper {i}
        -Titulo:{paper['titulo']}
        -Autores:{paper['autores']}
        -Año:{paper['año']}
        -Revista:{paper['revista']}
        -Citas:{paper['citas']}
        -Resumen:{paper['resumen'][:200]}
        -Url:{paper['url']}
        """
        return resumen_texto