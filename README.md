
# 📊 State of Data Brazil 2024 – App Interativo

Este repositório contém um aplicativo interativo desenvolvido com **Streamlit**, que permite a exploração personalizada dos dados da pesquisa **State of Data Brazil 2024**, conduzida pela comunidade Data Hackers em parceria com a Bain & Company.

## 🚀 Funcionalidades

- Filtro por cargo: Analista de Dados, Cientista de Dados ou Engenheiro de Dados.
- Gráficos dinâmicos sobre:
  - Faixa etária
  - Gênero
  - Cor/Raça/Etnia
  - Declaração de PCD
  - Tarefas mais comuns por perfil
  - Percepção de impacto na carreira por questões identitárias

## 🛠️ Tecnologias Utilizadas

- Python
- Streamlit
- Plotly
- Pandas

## ▶️ Como Executar Localmente

1. Clone este repositório:
```bash
git clone https://github.com/seu-usuario/state-of-data-2024.git
cd state-of-data-2024
```

2. Instale os requisitos:
```bash
pip install -r requirements.txt
```

3. Execute o aplicativo:
```bash
streamlit run State_of_Data_2024.py
```

4. O app estará disponível em: `http://localhost:8501/`

## 📁 Estrutura do Projeto

```
state-of-data-2024/
├── State_of_Data_2024.py         # Código principal do app Streamlit
├── df_survey.csv                 # Base de dados original da pesquisa
├── README.md
└── requirements.txt
```

## ✨ Créditos

- [Data Hackers](https://www.datahackers.com.br/)
- [Kaggle - Dataset](https://www.kaggle.com/datasets/datahackers/state-of-data-brazil-20242025)
