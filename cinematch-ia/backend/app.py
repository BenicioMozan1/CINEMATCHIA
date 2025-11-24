from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split
from typing import List, Optional

app = FastAPI()

try:
    df_itens = pd.read_csv("../data/itens.csv")
    df_avaliacoes = pd.read_csv("../data/avaliacoes.csv")
except FileNotFoundError:
    df_itens = pd.DataFrame(columns=["item_id", "nome", "generos", "descricao"])
    df_avaliacoes = pd.DataFrame(columns=["usuario_id", "item_id", "nota"])

df_itens["conteudo_texto"] = df_itens["generos"] + " " + df_itens["descricao"]
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df_itens["conteudo_texto"].fillna(""))

item_id_to_index = {id: idx for idx, id in enumerate(df_itens["item_id"])}
index_to_item_id = {idx: id for idx, id in enumerate(df_itens["item_id"])}

class RecomendarRequest(BaseModel):
    usuario_id: Optional[str] = None
    perfil_manual: Optional[List[int]] = None
    top_k: int = 5

def criar_vetor_perfil(item_ids: List[int]):
    indices = [item_id_to_index[iid] for iid in item_ids if iid in item_id_to_index]
    if not indices:
        return None
    return np.mean(tfidf_matrix[indices].toarray(), axis=0).reshape(1, -1)


@app.get("/itens")
def get_itens():
    return df_itens.to_dict(orient="records")

@app.get("/usuarios")
def get_usuarios():
    return df_avaliacoes["usuario_id"].unique().tolist()

@app.get("/historico/{usuario_id}")
def get_historico_usuario(usuario_id: str):
    """Retorna filmes que o usuário já avaliou."""
    user_ratings = df_avaliacoes[df_avaliacoes["usuario_id"] == usuario_id]
    if user_ratings.empty:
        return []

    historico = []
    for _, row in user_ratings.iterrows():
        item_id = row["item_id"]
        nota = row["nota"]
        filme = df_itens[df_itens["item_id"] == item_id]
        if not filme.empty:
            filme_data = filme.iloc[0]
            historico.append({
                "Filme": filme_data["nome"],
                "Gênero": filme_data["generos"],
                "Nota": int(nota),
                "Avaliação": "❤️ Gostou" if nota >= 4 else "👎 Não Gostou"
            })
    return sorted(historico, key=lambda x: x["Nota"], reverse=True)

@app.post("/recomendar")
def recomendar(request: RecomendarRequest):
    user_profile = None
    itens_para_filtrar = []
    itens_gabarito = []    
    metrica_disponivel = False
    if request.perfil_manual:
        user_profile = criar_vetor_perfil(request.perfil_manual)
        itens_para_filtrar = request.perfil_manual
    
    elif request.usuario_id:
        user_ratings = df_avaliacoes[
            (df_avaliacoes["usuario_id"] == request.usuario_id) & 
            (df_avaliacoes["nota"] >= 4)
        ]
        todos_itens_gostados = user_ratings["item_id"].tolist()

        if len(todos_itens_gostados) >= 2:
            treino_ids, teste_ids = train_test_split(
                todos_itens_gostados, test_size=0.2, random_state=42
            )
            user_profile = criar_vetor_perfil(treino_ids)
            itens_para_filtrar = treino_ids 
            itens_gabarito = teste_ids
            metrica_disponivel = True
        else:
            user_profile = criar_vetor_perfil(todos_itens_gostados)
            itens_para_filtrar = todos_itens_gostados

    if user_profile is None:
        raise HTTPException(status_code=404, detail="Perfil não pôde ser criado.")

    similarities = cosine_similarity(user_profile, tfidf_matrix)
    similar_indices = similarities[0].argsort()[::-1]

    recomendacoes = []
    count = 0

    for idx in similar_indices:
        item_id = index_to_item_id[idx]
        if item_id in itens_para_filtrar:
            continue

        item_data = df_itens[df_itens["item_id"] == item_id].iloc[0].to_dict()
        item_data["score_similaridade"] = float(similarities[0][idx])
        item_data["eh_relevante"] = item_id in itens_gabarito
        
        recomendacoes.append(item_data)
        count += 1
        if count >= request.top_k:
            break

    metrics_response = {"info": "Métricas indisponíveis."}
    if metrica_disponivel and itens_gabarito:
        acertos = sum(1 for r in recomendacoes if r["item_id"] in itens_gabarito)
        k = len(recomendacoes)
        total_escondidos = len(itens_gabarito)

        precision = acertos / k if k > 0 else 0
        recall = acertos / total_escondidos if total_escondidos > 0 else 0
        f1 = 0
        if (precision + recall) > 0:
            f1 = 2 * (precision * recall) / (precision + recall)

        metrics_response = {
            "precision": round(precision, 2),
            "recall": round(recall, 2),
            "f1_score": round(f1, 2)
        }

    return {
        "recomendacoes": recomendacoes,
        "metricas": metrics_response
    }