import folium
import time


# Criar um mapa centrado em São Paulo com um estilo diferente


from geopy.geocoders import Nominatim

# Criar um geolocalizador
geolocator = Nominatim(user_agent="meu_app")

# Buscar coordenadas de um local
location_inicial = geolocator.geocode("Benedito Bentes")
time.sleep(1)  # Aguardar 1 segundo para evitar sobrecarga no servidor
location_final = geolocator.geocode("Centro, Maceió")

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


#Calculando a rota mais curta com OSMNX
#weight é o peso que queremos otimizar, nesse caso a distância
caminho_mais_curto = nx.shortest_path(Grafo,no_inicio,no_final, weight='length')



# Desenhar a rota no mapa com Folium (usando ox.plot_route_folium)
for i in range(len(caminho_mais_curto)-1):
    no_de_inicio = Grafo.nodes[caminho_mais_curto[i]]
    no_de_fim  = Grafo.nodes[caminho_mais_curto[i+1]]
    folium.PolyLine(
        locations=[(no_de_inicio['y'], no_de_inicio['x']), (no_de_fim['y'], no_de_fim['x'])],
        color='blue',
        weight=1
    ).add_to(mapa)
    
mapa.save("mapa_rota.html")
