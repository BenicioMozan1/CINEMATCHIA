import pandas as pd
import os

# Ajuste de caminho para salvar na raiz/data quando rodado de scripts/
OUTPUT_DIR = "../data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- 1. Gerar itens.csv (60 Filmes) ---
filmes_data = [
    # --- FICÇÃO CIENTÍFICA (1-10) ---
    {"item_id": 1, "nome": "Matrix", "generos": "Ficção Ação", "descricao": "Um hacker descobre a realidade simulada e luta contra máquinas."},
    {"item_id": 2, "nome": "Interestelar", "generos": "Ficção Drama", "descricao": "Exploradores viajam pelo espaço para salvar a humanidade."},
    {"item_id": 3, "nome": "Star Wars: Uma Nova Esperança", "generos": "Ficção Aventura", "descricao": "Jedi lutam contra o Império Galáctico no espaço."},
    {"item_id": 4, "nome": "Blade Runner 2049", "generos": "Ficção Suspense", "descricao": "Um caçador de androides descobre segredos do passado."},
    {"item_id": 5, "nome": "Duna", "generos": "Ficção Aventura", "descricao": "Nobre luta por planeta deserto e especiarias vitais."},
    {"item_id": 6, "nome": "A Chegada", "generos": "Ficção Drama", "descricao": "Linguista tenta se comunicar com alienígenas que chegaram à Terra."},
    {"item_id": 7, "nome": "Ex Machina", "generos": "Ficção Suspense", "descricao": "Programador avalia inteligência artificial humanóide."},
    {"item_id": 8, "nome": "Perdido em Marte", "generos": "Ficção Aventura", "descricao": "Astronauta luta para sobreviver sozinho em Marte."},
    {"item_id": 9, "nome": "Avatar", "generos": "Ficção Ação", "descricao": "Humano se infiltra em tribo alienígena e se apaixona."},
    {"item_id": 10, "nome": "De Volta para o Futuro", "generos": "Ficção Comédia", "descricao": "Jovem viaja no tempo para os anos 50 em um carro."},
    # --- ANIMAÇÃO (11-20) ---
    {"item_id": 11, "nome": "Toy Story", "generos": "Animação Aventura", "descricao": "Brinquedos ganham vida quando humanos não estão vendo."},
    {"item_id": 12, "nome": "Coco", "generos": "Animação Fantasia", "descricao": "Menino visita terra dos mortos para encontrar músico."},
    {"item_id": 13, "nome": "Shrek", "generos": "Animação Comédia", "descricao": "Ogro e burro falante resgatam princesa de dragão."},
    {"item_id": 14, "nome": "Procurando Nemo", "generos": "Animação Aventura", "descricao": "Peixe cruza oceano para achar filho perdido."},
    {"item_id": 15, "nome": "Divertida Mente", "generos": "Animação Comédia", "descricao": "Emoções controlam a mente de uma garota."},
    {"item_id": 16, "nome": "O Rei Leão", "generos": "Animação Drama", "descricao": "Leão jovem foge após morte do pai e retorna para reinar."},
    {"item_id": 17, "nome": "Homem-Aranha no Aranhaverso", "generos": "Animação Ação", "descricao": "Várias versões do herói se unem em dimensões paralelas."},
    {"item_id": 18, "nome": "Os Incríveis", "generos": "Animação Ação", "descricao": "Família de heróis sai da aposentadoria para salvar mundo."},
    {"item_id": 19, "nome": "A Viagem de Chihiro", "generos": "Animação Fantasia", "descricao": "Garota trabalha em casa de banhos para espíritos."},
    {"item_id": 20, "nome": "Wall-E", "generos": "Animação Ficção", "descricao": "Robô solitário limpa a Terra e acha amor no espaço."},
    # --- CRIME / AÇÃO (21-30) ---
    {"item_id": 21, "nome": "O Poderoso Chefão", "generos": "Crime Drama", "descricao": "Saga de família mafiosa e poder no crime organizado."},
    {"item_id": 22, "nome": "Pulp Fiction", "generos": "Crime Drama", "descricao": "Histórias de violência e redenção de criminosos."},
    {"item_id": 23, "nome": "Cidade de Deus", "generos": "Crime Drama", "descricao": "Vida no tráfico de drogas no Rio de Janeiro."},
    {"item_id": 24, "nome": "Clube da Luta", "generos": "Drama Suspense", "descricao": "Homens criam clube de luta clandestino contra o sistema."},
    {"item_id": 25, "nome": "Coringa", "generos": "Drama Crime", "descricao": "Comediante falido enlouquece e causa caos na cidade."},
    {"item_id": 26, "nome": "John Wick", "generos": "Ação Suspense", "descricao": "Assassino vinga morte de cachorro contra máfia."},
    {"item_id": 27, "nome": "Batman: O Cavaleiro das Trevas", "generos": "Ação Crime", "descricao": "Herói luta contra o caos causado pelo Coringa."},
    {"item_id": 28, "nome": "Seven", "generos": "Crime Suspense", "descricao": "Detetives caçam serial killer baseado nos sete pecados."},
    {"item_id": 29, "nome": "Os Bons Companheiros", "generos": "Crime Drama", "descricao": "Ascensão e queda de mafiosos em Nova York."},
    {"item_id": 30, "nome": "Scarface", "generos": "Crime Ação", "descricao": "Imigrante se torna poderoso chefão do tráfico em Miami."},
    # --- TERROR / SUSPENSE (31-40) ---
    {"item_id": 31, "nome": "O Iluminado", "generos": "Terror Suspense", "descricao": "Escritor enlouquece em hotel isolado na neve."},
    {"item_id": 32, "nome": "Psicose", "generos": "Terror Suspense", "descricao": "Secretária se hospeda em motel com dono perturbado."},
    {"item_id": 33, "nome": "Corra!", "generos": "Terror Suspense", "descricao": "Jovem visita família da namorada e descobre segredo sombrio."},
    {"item_id": 34, "nome": "O Exorcista", "generos": "Terror Drama", "descricao": "Padres tentam salvar menina possuída por demônio."},
    {"item_id": 35, "nome": "It: A Coisa", "generos": "Terror Fantasia", "descricao": "Crianças enfrentam palhaço assassino que muda de forma."},
    {"item_id": 36, "nome": "Hereditário", "generos": "Terror Drama", "descricao": "Família lida com segredos ancestrais e cultos malignos."},
    {"item_id": 37, "nome": "Invocação do Mal", "generos": "Terror Suspense", "descricao": "Investigadores paranormais ajudam família assombrada."},
    {"item_id": 38, "nome": "Alien", "generos": "Terror Ficção", "descricao": "Tripulação espacial é caçada por criatura mortal."},
    {"item_id": 39, "nome": "Silêncio dos Inocentes", "generos": "Suspense Crime", "descricao": "Agente entrevista canibal para pegar outro assassino."},
    {"item_id": 40, "nome": "Jogos Mortais", "generos": "Terror Suspense", "descricao": "Vítimas presas em armadilhas mortais testam vontade de viver."},
    # --- ROMANCE / COMÉDIA (41-50) ---
    {"item_id": 41, "nome": "Titanic", "generos": "Romance Drama", "descricao": "Jovem casal se apaixona em navio que vai afundar."},
    {"item_id": 42, "nome": "La La Land", "generos": "Romance Musical", "descricao": "Músico e atriz tentam equilibrar amor e carreira."},
    {"item_id": 43, "nome": "O Diário de uma Paixão", "generos": "Romance Drama", "descricao": "História de amor lida por idoso para esposa com Alzheimer."},
    {"item_id": 44, "nome": "Orgulho e Preconceito", "generos": "Romance Drama", "descricao": "Jovem aristocrata lida com classes sociais e amor."},
    {"item_id": 45, "nome": "Simplesmente Amor", "generos": "Romance Comédia", "descricao": "Várias histórias de amor se cruzam no Natal."},
    {"item_id": 46, "nome": "Se Beber, Não Case!", "generos": "Comédia Aventura", "descricao": "Amigos buscam noivo perdido após despedida de solteiro."},
    {"item_id": 47, "nome": "As Branquelas", "generos": "Comédia Crime", "descricao": "Agentes do FBI se disfarçam de herdeiras loiras."},
    {"item_id": 48, "nome": "Meninas Malvadas", "generos": "Comédia Escola", "descricao": "Garota nova enfrenta grupo popular da escola."},
    {"item_id": 49, "nome": "Superbad", "generos": "Comédia Adolescente", "descricao": "Amigos tentam comprar bebida para festa antes da faculdade."},
    {"item_id": 50, "nome": "Um Lugar Chamado Notting Hill", "generos": "Romance Comédia", "descricao": "Dono de livraria se apaixona por estrela de cinema."},
    # --- DRAMA / ÉPICO (51-60) ---
    {"item_id": 51, "nome": "A Lista de Schindler", "generos": "Drama Guerra", "descricao": "Empresário salva judeus durante o Holocausto nazista."},
    {"item_id": 52, "nome": "O Resgate do Soldado Ryan", "generos": "Guerra Ação", "descricao": "Soldados buscam paraquedista atrás das linhas inimigas."},
    {"item_id": 53, "nome": "Forrest Gump", "generos": "Drama Comédia", "descricao": "Homem simples vive momentos históricos importantes."},
    {"item_id": 54, "nome": "Gladiador", "generos": "Ação Drama", "descricao": "General romano vira escravo e busca vingança na arena."},
    {"item_id": 55, "nome": "Parasita", "generos": "Drama Suspense", "descricao": "Família pobre se infiltra na vida de família rica."},
    {"item_id": 56, "nome": "12 Homens e uma Sentença", "generos": "Drama Tribunal", "descricao": "Jurado tenta convencer outros da inocência de réu."},
    {"item_id": 57, "nome": "Coração Valente", "generos": "Guerra Ação", "descricao": "Guerreiro escocês lidera revolta pela independência."},
    {"item_id": 58, "nome": "O Pianista", "generos": "Drama Guerra", "descricao": "Músico judeu luta para sobreviver em Varsóvia destruída."},
    {"item_id": 59, "nome": "Green Book", "generos": "Drama Biografia", "descricao": "Pianista negro e motorista branco viajam pelo sul racista."},
    {"item_id": 60, "nome": "Sociedade dos Poetas Mortos", "generos": "Drama Escola", "descricao": "Professor inspira alunos a viverem intensamente."},
]

df_itens = pd.DataFrame(filmes_data)
df_itens.to_csv(f"{OUTPUT_DIR}/itens.csv", index=False)
print(f"itens.csv gerado: {len(df_itens)} filmes.")

# --- 2. Gerar avaliacoes.csv (8 Usuários) ---
avaliacoes_data = []

def add_notas(user, ids_bons, ids_ruins):
    for i in ids_bons:
        avaliacoes_data.append({"usuario_id": user, "item_id": i, "nota": 5})
    for i in ids_ruins:
        avaliacoes_data.append({"usuario_id": user, "item_id": i, "nota": 1})

add_notas("Alice", [1, 2, 3, 4, 5, 8, 9], [41, 43, 45])
add_notas("Bruno", [11, 12, 13, 14, 15, 17, 20], [26, 28, 31, 39])
add_notas("Carla", [21, 22, 23, 29, 30, 27], [11, 13, 46, 47])
add_notas("Diego", [31, 32, 33, 34, 35, 36, 37], [41, 53, 15])
add_notas("Elena", [41, 42, 43, 44, 45, 50], [1, 4, 24, 26])
add_notas("Fabio", [51, 52, 54, 57, 58, 21], [11, 12, 47, 48])
add_notas("Gabriela", [1, 3, 38, 39, 7, 33], [42, 45, 53])
add_notas("Hugo", [26, 27, 46, 47, 49, 13], [43, 44, 51])

df_avaliacoes = pd.DataFrame(avaliacoes_data)
df_avaliacoes.to_csv(f"{OUTPUT_DIR}/avaliacoes.csv", index=False)
print(f"avaliacoes.csv gerado: {len(df_avaliacoes)} avaliações.")