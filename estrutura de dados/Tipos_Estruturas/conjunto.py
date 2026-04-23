#CONJUNTO (É POSSIVEL UNIR NÚMEROS, STRINGS) 

conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6, "Ola"}

#UNIÃO (JUNTAR OS DOIS CONJUNTOS SEM REPETIÇÃO)

uniao = conjunto_a | conjunto_b #OU PODE SE USAR AO INVÉS DA BARRA (conjunto_a.union(conjunto_b))

print(uniao) #{1, 2, 3, 4, 5, 6}

#INTERSECÇÃO (JUNTA APENAS ELEMENTOS EM COMUM)

inter = conjunto_a & conjunto_b #OU PODE SE USAR AO INVÉS DO & (conjunto_a.intersection(conjunto_b))

print(inter) 

#DIFERENÇA (ESTÃO NO CONJUNTO A MAS NÃO ESTÃO NO B)

difer = conjunto_a - conjunto_b #OU PODE SE USAR AO INVÉS DO - (conjunto_a.difference(conjunto_b))

print(difer) 

#DIFERENÇA SIMETRICA (ELEMENTOS QUE ESTÃO EM AMBOS NÃO SÃO EXIBIDOS)

difer_sim = conjunto_a ^ conjunto_b #OU PODE SE USAR AO INVÉS DO - (conjunto_a.O .symmetric_difference(conjunto.b))
print(difer_sim)