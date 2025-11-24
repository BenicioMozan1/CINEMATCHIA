==============================================================================
PROJETO: CINEMATCH AI - SISTEMA DE RECOMENDAÇÃO DE FILMES
==============================================================================

1. OBJETIVO DO SISTEMA
------------------------------------------------------------------------------
O objetivo deste projeto é desenvolver um sistema de recomendação de filmes utilizando a técnica de Filtragem Baseada em Conteúdo (Content-Based Filtering). 

O sistema deve ser capaz de sugerir filmes a um usuário com base na similaridade entre o perfil de gosto desse usuário e as características textuais dos filmes (gênero e sinopse), sem utilizar dados de outros usuários (filtragem colaborativa). O projeto inclui uma interface gráfica interativa (Frontend) e uma API robusta (Backend), além de métricas de validação em tempo real.

2. COMO RODAR O PROJETO
------------------------------------------------------------------------------
Pré-requisitos: Python instalado.

PASSO A: Instalação das Dependências
Abra o terminal na pasta do projeto e execute:
   pip install fastapi uvicorn pandas numpy scikit-learn streamlit requests pydantic matplotlib plotly

PASSO B: Geração dos Dados (Executar uma única vez)
Antes de rodar o sistema, gere os arquivos CSV (itens.csv e avaliacoes.csv):
   cd scripts
   python gerar_dados.py
   cd ..

PASSO C: Iniciar o Backend (API)
Em um terminal, na raiz do projeto, execute:
   uvicorn backend.app:app --reload

   * O servidor iniciará em: http://127.0.0.1:8000

PASSO D: Iniciar o Frontend (Interface)
Em um NOVO terminal, na raiz do projeto, execute:
   streamlit run frontend/ui.py

   * O navegador abrirá automaticamente a aplicação.

3. COMO FOI FEITA A VETORIZAÇÃO
------------------------------------------------------------------------------
Utilizamos a técnica de Processamento de Linguagem Natural (NLP) chamada TF-IDF (Term Frequency-Inverse Document Frequency).

- Input: Para cada filme, concatenamos as colunas "Gêneros" e "Descrição".
- Processo: O algoritmo TF-IDF transforma esse texto em um vetor numérico de alta dimensão.
- Lógica: Ele atribui pesos maiores para palavras raras e específicas (ex: "Jedi", "Alienígena") e pesos menores para palavras muito comuns e genéricas (ex: "filme", "vida"), criando uma "assinatura digital" única para o conteúdo de cada filme.

4. COMO O PERFIL DO USUÁRIO É CONSTRUÍDO
------------------------------------------------------------------------------
O perfil do usuário é representado por um "Vetor Centróide".

- Método: Calculamos a média aritmética dos vetores TF-IDF de todos os filmes que o usuário avaliou positivamente (Nota >= 4) ou selecionou manualmente no modo "Criar Gosto Manual".
- Resultado: Isso cria um vetor abstrato que representa o "gosto médio" do usuário no espaço vetorial. Por exemplo, se o usuário gosta de muitos filmes de terror e ficção, seu vetor apontará para a região do espaço onde esses temas se sobrepõem.

5. MÉTRICA DE SIMILARIDADE ESCOLHIDA
------------------------------------------------------------------------------
Utilizamos a Similaridade do Cosseno (Cosine Similarity).

- Definição: Mede o cosseno do ângulo entre dois vetores (Vetor do Usuário vs. Vetor do Filme).
- Por que escolhemos: Diferente da Distância Euclidiana, o Cosseno foca na orientação do vetor e não na sua magnitude. Isso é ideal para textos, pois não penaliza descrições mais longas ou mais curtas, focando apenas na compatibilidade do conteúdo (direção do tema).
- Escala: 
  * 1.0 (Ângulo 0°): Os itens são idênticos em conteúdo.
  * 0.0 (Ângulo 90°): Os itens não têm nada a ver um com o outro.

6. CÁLCULO DE PRECISION, RECALL E F1-SCORE
------------------------------------------------------------------------------
Para validar o sistema cientificamente, implementamos uma estratégia de validação cruzada "Hold-out" (80/20) para os perfis históricos.

- Divisão: Ao selecionar um usuário, o sistema separa aleatoriamente 20% dos filmes que ele gosta para serem o "Gabarito Oculto" (Teste) e usa os outros 80% para treinar o perfil.

Métricas Calculadas sobre o Top-K recomendações:

A) PRECISION (Precisão): Qualidade da Sugestão
   - Fórmula: (Acertos na Lista de Recomendação) / (Total de Filmes Recomendados)
   - Significado: De 5 filmes que mostramos, quantos o usuário realmente gosta?

B) RECALL (Revocação): Cobertura do Gosto
   - Fórmula: (Acertos na Lista de Recomendação) / (Total de Filmes no Gabarito Oculto)
   - Significado: De todos os filmes escondidos que o usuário gosta, quantos conseguimos resgatar?

C) F1-SCORE: Equilíbrio
   - Fórmula: 2 * (Precision * Recall) / (Precision + Recall)
   - Significado: Média harmônica que penaliza sistemas viciados (que chutam muito ou arriscam pouco).

7. INTERPRETAÇÃO DOS RESULTADOS
------------------------------------------------------------------------------
No dashboard, os resultados são interpretados da seguinte forma:

- Tabela de Sugestões: 
  * Linhas destacadas em VERDE ESCURO indicam "Acertos" (True Positives). São filmes que estavam na base de teste oculta e o modelo conseguiu prever corretamente.
  
- Gráfico de Radar (Visualização):
  * Mostra a sobreposição entre o polígono do "Seu Perfil" (Azul) e o "Filme Recomendado" (Verde). Quanto maior a sobreposição de áreas, maior a afinidade visual nos gêneros analisados.

- Valores das Métricas:
  * Um Recall alto indica que o sistema é bom em encontrar "tudo o que você gosta".
  * Uma Precision alta indica que o sistema é "confiável" e erra pouco.