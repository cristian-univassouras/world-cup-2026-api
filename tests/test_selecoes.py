BRASIL = {
    "nome": "Brasil",
    "pais": "Brasil",
    "grupo": "A",
    "confederacao": "CONMEBOL",
    "treinador": "Dorival Junior",
    "fase_atual": "Grupos",
}


def test_criar_selecao(client):
    response = client.post("/selecoes/", json=BRASIL)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Brasil"
    assert data["grupo"] == "A"
    assert data["confederacao"] == "CONMEBOL"
    assert "id" in data


def test_listar_selecoes(client):
    client.post("/selecoes/", json=BRASIL)
    response = client.get("/selecoes/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["nome"] == "Brasil"


def test_buscar_selecao_por_id(client):
    created = client.post("/selecoes/", json=BRASIL).json()
    response = client.get(f"/selecoes/{created['id']}")
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == "Brasil"
    assert data["id"] == created["id"]


def test_atualizar_selecao(client):
    created = client.post("/selecoes/", json=BRASIL).json()
    atualizado = {**BRASIL, "fase_atual": "Oitavas"}
    response = client.put(f"/selecoes/{created['id']}", json=atualizado)
    assert response.status_code == 200
    assert response.json()["fase_atual"] == "Oitavas"


def test_deletar_selecao(client):
    created = client.post("/selecoes/", json=BRASIL).json()
    response = client.delete(f"/selecoes/{created['id']}")
    assert response.status_code == 200
    get_response = client.get(f"/selecoes/{created['id']}")
    assert get_response.status_code == 404


def test_buscar_selecao_inexistente(client):
    response = client.get("/selecoes/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Seleção não encontrada"
