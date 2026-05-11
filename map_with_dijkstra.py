import folium
import time


# Criar um mapa centrado em São Paulo com um estilo diferente


from geopy.geocoders import Nominatim

# Criar um geolocalizador
geolocator = Nominatim(user_agent="meu_app")

# Buscar coordenadas de um local
lugar1 = input("Digite o local de partida: ")
lugar2 = input("Digite o local de destino: ")


location_inicial = geolocator.geocode(lugar1)
time.sleep(1)  # Aguardar 1 segundo para evitar sobrecarga no servidor
location_final = geolocator.geocode(lugar2)

print(location_inicial.latitude, location_inicial.longitude)
print(location_final.latitude, location_final.longitude)

lista = location_inicial.address.split(", ")
end_formatado_inicio = [lista[0], lista[3]]

lista_final = location_final.address.split(", ")
end_formatado_final = [lista_final[0], lista_final[3]]

mapa = folium.Map(location=[location_inicial.latitude, location_inicial.longitude], zoom_start=13)

folium.Marker(location=[location_inicial.latitude, location_inicial.longitude], popup=end_formatado_inicio[0:]).add_to(mapa)

folium.Marker(location=[location_final.latitude, location_final.longitude], popup=end_formatado_final[0:]).add_to(mapa)


#Criando caminhos com OSMNX
import osmnx as ox
import networkx as nx




ponto_central = ((location_inicial.latitude + location_final.latitude) / 2, (location_inicial.longitude + location_final.longitude) / 2)

Grafo = ox.graph_from_point(ponto_central, dist=10000, network_type='drive')


#Encontrando nós mais próximos com OSMNX
no_inicio = ox.nearest_nodes(Grafo, location_inicial.longitude, location_inicial.latitude)
no_final = ox.nearest_nodes(Grafo, location_final.longitude, location_final.latitude)

#Criando dicionario para passar a classe dijkstra
dicionarioDeGrafo = {}
for u in Grafo.nodes:
    dicionarioDeGrafo[u] = {}
    for v, key_dict in Grafo[u].items():
        # key_dict é {key: attr_dict}
        for key, attr in key_dict.items():
            dicionarioDeGrafo[u][v] = attr['length']  # aqui pegamos o 'length' correto
            break  # só precisa da primeira aresta se houver múltiplas

#Calculando a rota mais curta com Dijkstra
from dijkstra import Dijkstra
dijkstra = Dijkstra(dicionarioDeGrafo)
caminho_mais_curto = dijkstra.shortest_path(no_inicio, no_final)



# Desenhar a rota no mapa com Folium (usando ox.plot_route_folium)
for i in range(len(caminho_mais_curto)-1):
    no_de_inicio = Grafo.nodes[caminho_mais_curto[i]]
    no_de_fim  = Grafo.nodes[caminho_mais_curto[i+1]]
    folium.PolyLine(
        locations=[(no_de_inicio['y'], no_de_inicio['x']), (no_de_fim['y'], no_de_fim['x'])],
        color='blue',
        weight=2
    ).add_to(mapa)
mapa.save("mapa_dijkstra.html")


from visualization import plot_route_folium

mapaFolium = plot_route_folium(
    Grafo,
    dicionarioDeGrafo,
    caminho_mais_curto,
    raio_m=300,               
    nome_origem= lugar1,
    nome_destino=lugar2
)

mapaFolium.save("mapa_rota.html")
