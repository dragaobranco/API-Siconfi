import pandas as pd
import requests
from time import sleep
import urllib

def obter_dados_rgf(ano, periodicidade, periodo, esfera, poder, ente):
    """
    Obtém dados do RGF disponíveis na API do Siconfi (Secretaria do Tesouro Nacional) e retorna um DataFrame consolidado.
    São obtidos os dados de todos os anexos disponíveis.
    
    Args:
        ano: Ano do exercício
        periodicidade: Periodicidade de envio do Relatório ("Q" para Quadrimestral e "S" para Semestral)
        periodo: Número do período
        esfera: Código da esfera administrativa
        poder: Código do poder público
        ente: Código do ente federativo
        
    Returns:
        DataFrame contendo os dados do RGF
    """
    rgf_individual = pd.DataFrame()
  
    lista_anexo = ['RGF-Anexo 01', 'RGF-Anexo 02', 'RGF-Anexo 03', 'RGF-Anexo 04', 'RGF-Anexo 05']
    
    for anexo in lista_anexo:     
        anexo = urllib.parse.quote(anexo)

        offset = 0
        continua = True
        while continua:
            url = f'https://apidatalake.tesouro.gov.br/ords/siconfi/tt//rgf?\
                    an_exercicio={ano}\
                    &in_periodicidade={periodicidade}\
                    &nr_periodo={periodo}\
                    &co_tipo_demonstrativo=RGF\
                    &no_anexo={anexo}\
                    &co_esfera={esfera}\
                    &co_poder={poder}\
                    &id_ente={ente}\
                    &offset={offset}'

            try:
                resposta = requests.get(url.replace(' ',''))
                resposta.raise_for_status()  # Lança um erro caso o status da resposta não seja 200
                dados = resposta.json()
            except requests.RequestException as e:
                print(f"Erro na requisição: {e}")
                break

            items = dados['items']
            rgf_paginado = pd.DataFrame.from_dict(items)
            rgf_individual = pd.concat([rgf_individual,rgf_paginado], ignore_index = True)
    
            offset = offset + 1
            continua = dados['hasMore']
    
            sleep(1) # inserido em razão de limitação imposta na documentação: "ATENÇÃO: Para fins de performance, o limite é de uma (01) requisição por segundo."
        
    return rgf_individual

ano = '2025'
periodicidade = 'Q'
periodo = '1'
esfera = 'M'
poder = 'E'
ente = '2300101'
rgf = obter_dados_rgf(ano, periodicidade, periodo, esfera, poder, ente)

rgf.to_excel(f'RGF {periodo}º {periodicidade} de {ano} - {ente}.xlsx', index = False)