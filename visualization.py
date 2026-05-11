import folium

def plot_route_folium(
    Grafo,
    dicionarioDeGrafo,
    caminho_mais_curto,
    raio_m=300,
    title="Rota Otimizada",
    nome_origem="Origem",
    nome_destino ="Destino"
):
    """
    Gera um mapa Folium com a rota destacada e pesos apenas das arestas dentro do raio em METROS.
    Inclui marcador especial para ponto inicial e final da rota.
    """
    if not caminho_mais_curto or len(caminho_mais_curto) < 2:
        raise ValueError("A rota precisa ter pelo menos 2 nós.")

    # Coordenadas centrais da rota
    xs = [Grafo.nodes[n]['x'] for n in caminho_mais_curto]
    ys = [Grafo.nodes[n]['y'] for n in caminho_mais_curto]
    lat_central = sum(ys) / len(ys)
    lon_central = sum(xs) / len(xs)

    # Cria mapa Folium
    mapa = folium.Map(location=[lat_central, lon_central], zoom_start=16, tiles="CartoDB positron")

    # Subgrafo dentro do raio (conversão: metros -> graus)
    raio_deg = raio_m / 1000000
    x_min, x_max = min(xs) - raio_deg, max(xs) + raio_deg
    y_min, y_max = min(ys) - raio_deg, max(ys) + raio_deg
    sub_nodes = [n for n, data in Grafo.nodes(data=True)
                 if x_min <= data['x'] <= x_max and y_min <= data['y'] <= y_max]

    # --- Fundo leve (arestas dentro do raio) ---
    for u, v, key, data in Grafo.edges(keys=True, data=True):
        if u in sub_nodes and v in sub_nodes:
            folium.PolyLine(
                locations=[(Grafo.nodes[u]['y'], Grafo.nodes[u]['x']),
                           (Grafo.nodes[v]['y'], Grafo.nodes[v]['x'])],
                color='gray',
                weight=1,
                opacity=0.4
            ).add_to(mapa)
            
            # Pesos (azuis) das arestas no raio
            if u in dicionarioDeGrafo and v in dicionarioDeGrafo[u]:
                peso = dicionarioDeGrafo[u][v]
                lat_mid = (Grafo.nodes[u]['y'] + Grafo.nodes[v]['y']) / 2
                lon_mid = (Grafo.nodes[u]['x'] + Grafo.nodes[v]['x']) / 2
                folium.Marker(
                    location=[lat_mid, lon_mid],
                    icon=folium.DivIcon(html=f"<div style='font-size:13px;color:blue;'>{peso:.0f}</div>")
                ).add_to(mapa)

    # --- Destacar rota ---
    for i in range(len(caminho_mais_curto)-1):
        u, v = caminho_mais_curto[i], caminho_mais_curto[i+1]
        folium.PolyLine(
            locations=[(Grafo.nodes[u]['y'], Grafo.nodes[u]['x']),
                       (Grafo.nodes[v]['y'], Grafo.nodes[v]['x'])],
            color='red',
            weight=3,
            opacity=0.4
        ).add_to(mapa)

        # Peso destacado da rota (vermelho e maior)
        if u in dicionarioDeGrafo and v in dicionarioDeGrafo[u]:
            peso = dicionarioDeGrafo[u][v]
            lat_mid = (Grafo.nodes[u]['y'] + Grafo.nodes[v]['y']) / 2
            lon_mid = (Grafo.nodes[u]['x'] + Grafo.nodes[v]['x']) / 2
            folium.Marker(
                location=[lat_mid, lon_mid],
                icon=folium.DivIcon(html=f"<div style='font-size:9px;color:red;font-weight:bold;'>{peso:.0f}</div>")
            ).add_to(mapa)

    # --- Nós da rota (círculos pequenos vermelhos) ---
    for n in caminho_mais_curto:
        folium.CircleMarker(
            location=[Grafo.nodes[n]['y'], Grafo.nodes[n]['x']],
            radius=3,
            color='red',
            fill=True,
            fill_color='red'
        ).add_to(mapa)

    # --- Marcadores especiais ---
    origem = caminho_mais_curto[0]
    destino = caminho_mais_curto[-1]

    folium.Marker(
        location=[Grafo.nodes[origem]['y'], Grafo.nodes[origem]['x']],
        popup=nome_origem,
        tooltip="Ponto Inicial",
        icon=folium.Icon(color="green", icon="play", prefix="fa")
    ).add_to(mapa)

    folium.Marker(
        location=[Grafo.nodes[destino]['y'], Grafo.nodes[destino]['x']],
        popup=nome_destino,
        tooltip="Ponto Final",
        icon=folium.Icon(color="red", icon="stop", prefix="fa")
    ).add_to(mapa)

    return mapa
