"""
4.  Crie uma função chamada estatisticas que receba qualquer quantidade de números usando *args.

A função deve retornar um dicionário contendo:

"soma" → soma de todos os números

"media" → média dos números

"maior" → maior número

"menor" → menor número
"""
def estatisticas(*args):
    if len(args) == 0:
        return {
            "soma": 0,
            "media": 0,
            "maior": None,
            "menor": None
        }
    
    soma = sum(args)
    media = soma / len(args)
    maior = max(args)
    menor = min(args)
    
    return {
        "soma": soma,
        "media": media,
        "maior": maior,
        "menor": menor
    }

print(estatisticas(10, 20, 30, 40, 50))  