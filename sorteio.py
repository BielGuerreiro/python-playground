import random
import time

def iniciar_simulacao():
    print("--- INICIANDO PROTOCOLO VINGADORES ---\n")
    time.sleep(1) # Dá uma pausa dramática de 1 segundo
    
    # Lista de Heróis e seus poderes (de 0 a 100)
    herois = {
        "Homem de Ferro": 95,
        "Capitão América": 85,
        "Thor": 99,
        "Hulk": 98,
        "Viúva Negra": 80,
        "Homem-Aranha": 88
    }

    # Lista de Vilões e seus poderes
    viloes = {
        "Thanos": 99,
        "Loki": 90,
        "Ultron": 94,
        "Duende Verde": 85,
        "Hela": 97
    }

    # Escolhe um aleatório de cada lista
    nome_heroi, poder_heroi = random.choice(list(herois.items()))
    nome_vilao, poder_vilao = random.choice(list(viloes.items()))

    print(f"🚨 ALERTA DE BATALHA: {nome_heroi} encontrou {nome_vilao}!")
    print("Processando combate...")
    time.sleep(2)
    
    print(f"\nFicha Técnica:")
    print(f"🔵 {nome_heroi} (Poder: {poder_heroi})")
    print(f"🔴 {nome_vilao} (Poder: {poder_vilao})")
    print("-" * 30)

    # Lógica simples de quem ganha
    # Adicionamos um fator sorte para não ser sempre o mais forte que ganha
    fator_sorte_heroi = random.randint(1, 10)
    fator_sorte_vilao = random.randint(1, 10)

    total_heroi = poder_heroi + fator_sorte_heroi
    total_vilao = poder_vilao + fator_sorte_vilao

    if total_heroi > total_vilao:
        print(f"🏆 VENCEDOR: {nome_heroi} salvou o dia!")
    elif total_vilao > total_heroi:
        print(f"💀 VENCEDOR: {nome_vilao} derrotou o herói...")
    else:
        print("🤝 EMPATE! A batalha destruiu a cidade, mas ambos fugiram.")

if __name__ == "__main__":
    iniciar_simulacao()