from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from difflib import SequenceMatcher

app = FastAPI(title="API Similaridade de Produtos")

class Consulta(BaseModel):
    descricao: str

produtosMock = [
    {
        "item_id": 15350815,
        "descricao": "DIAMETRO ENVILOCS ROLAMENT: 150MMH9",
        "texto_ia": "Sim, o material existe e atende exatamente às especificações solicitadas.",
        "codigo": "ROL-150-MH9",
        "valor": 150090,
        "moeda": "BRL",
        "quantidade_estoque": 45,
        "unidade_medida": "UNIDADE",
        "categoria": "ROLAMENTOS",
        "fornecedor": "SKF Brasil"
    },
    {
        "item_id": 15365309,
        "descricao": "ROLAMENTO ROLOS CILINDRICOS DIAMETRO INTERNO: 60MM DIAMETRO EXTERNO: 130MM LARGURA: 46MM",
        "texto_ia": "Não existe exatamente igual, mas existe um similar compatível com o solicitado.",
        "codigo": "ROL-060-130",
        "valor": 120000,
        "moeda": "BRL",
        "quantidade_estoque": 120,
        "unidade_medida": "UNIDADE",
        "categoria": "ROLAMENTOS",
        "fornecedor": "FAG Schaeffler Brasil"
    },
    {
        "item_id": 17890421,
        "descricao": "ROLAMENTO ESFERICO AUTOALINHANTE DIAMETRO INTERNO: 80MM",
        "texto_ia": "Sim, o material existe e é amplamente utilizado em aplicações industriais.",
        "codigo": "ROL-080-AUTO",
        "valor": 98000,
        "moeda": "CNY",
        "quantidade_estoque": 300,
        "unidade_medida": "UNIDADE",
        "categoria": "ROLAMENTOS",
        "fornecedor": "SKF China"
    }
]

def similaridade(a: str, b: str) -> float:
    return SequenceMatcher(None, a.upper(), b.upper()).ratio()

@app.post("/buscar-produto")
def buscar_produto(body: Consulta):
    melhor_score = 0
    melhor_produto = None

    for produto in produtosMock:
        score = similaridade(body.descricao, produto["descricao"])
        if score > melhor_score:
            melhor_score = score
            melhor_produto = produto

    if melhor_score < 0.5:
        raise HTTPException(status_code=404, detail="Nenhum produto similar encontrado")

    return {
        "similaridade": round(melhor_score, 2),
        "produto": melhor_produto
    }

@app.get("/")
def healthcheck():
    return {"status": "ok"}
