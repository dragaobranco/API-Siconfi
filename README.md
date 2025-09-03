# Extração de Dados do RGF – API Siconfi

Este projeto realiza a **extração automatizada** de dados do **Relatório de Gestão Fiscal (RGF)** por meio da **API do Siconfi** (Secretaria do Tesouro Nacional).  
Os dados de diferentes anexos são consolidados em um **DataFrame do Pandas** e exportados para **Excel**.

---

## 🚀 Funcionalidades
- Consulta a API oficial do Siconfi/STN.  
- Realiza extração de todos os anexos do RGF: Anexo 01 a Anexo 05.  
- Monta um DataFrame consolidado com os dados obtidos.  
- Exporta o resultado para arquivo Excel.  
- Respeita a limitação de **1 requisição por segundo**, conforme a documentação da API.  

---

## 📋 Pré-requisitos
Antes de executar, instale as dependências necessárias:

```bash
pip install pandas requests openpyxl
```

---

## 📂 Estrutura do projeto
- `script.py` → Código principal para extração dos dados.  
- `RGF ...xlsx` → Arquivo Excel gerado com os dados extraídos.  

---

## ▶️ Como usar
1. Clone este repositório:
   ```bash
   git clone https://github.com/seuusuario/rgf-siconfi.git
   cd rgf-siconfi
   ```

2. Edite os parâmetros no código conforme necessário:
   - `ano` → ano do exercício  
   - `periodicidade` → "Q" (Quadrimestral) ou "S" (Semestral)  
   - `periodo` → número do período (ex.: 1, 2, 3...)  
   - `esfera` → código da esfera administrativa (ex.: M = Município)  
   - `poder` → código do poder (ex.: E = Executivo)  
   - `ente` → código do ente federativo (IBGE)  

3. Execute o script:
   ```bash
   python script.py
   ```

4. O Excel com os dados extraídos será gerado no diretório do projeto.  

---

## 📝 Observações
- Os dados utilizados são **públicos** e disponibilizados pela Secretaria do Tesouro Nacional.  
- A documentação oficial da API está disponível em: [https://apidatalake.tesouro.gov.br/ords/siconfi/tt/](https://apidatalake.tesouro.gov.br/ords/siconfi/tt/).  

---

## ⚖️ Licença
Este projeto é distribuído sob a licença **MIT**, permitindo livre uso, modificação e distribuição.  
