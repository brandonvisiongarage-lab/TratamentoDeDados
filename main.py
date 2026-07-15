from tratamento import(
    padronizar_idade,
    padronizar_codigo_postal,
    padronizar_telefone,
    padronizar_tempo_japao,
    padronizar_altura,
    padronizar_peso
)

candidato_teste = {
    "Nome" : " Brandon Matsubara ",
    "Idade" : " 38 anos ",
    "Codigo Postal" : " 4700353 ",
    "Numero de Telefone" : " 09092297114 ",
    "Tempo de Japao" : " 14 ",
    "Altura" : " 176,8 ",
    "Peso" : " 77.99 ",
}

candidato_tratado = {
    "Nome" : candidato_teste["Nome"].strip().title(),
    "Idade" : padronizar_idade (candidato_teste["Idade"]),
    "Codigo Postal": padronizar_codigo_postal(candidato_teste["Codigo Postal"]),
    "Numero de Telefone" : padronizar_telefone(candidato_teste["Numero de Telefone"]),
    "Tempo de Japao" : padronizar_tempo_japao(candidato_teste["Tempo de Japao"]),
    "Altura" : padronizar_altura(candidato_teste["Altura"]),
    "Peso" : padronizar_peso(candidato_teste["Peso"])
}

print( "Dados Originais")
print(candidato_teste)

print("\nDados Tratados")

for campo, valor in candidato_tratado.items():
    print(f"{campo} : {valor}")