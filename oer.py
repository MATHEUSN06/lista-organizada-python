def menor(lista: list, pos: int)->int:
    aux = lista[pos]
    aux_pox = pos

    while pos < len(lista):
        if lista[pos]<aux:
            aux_pox = pos
            aux = lista[pos]
        pos = pos + 1

    return aux_pox  
 
def sort(lista: list):
    for i in range(len(lista)):
        pos = menor(lista,i)  
        #troca
        aux = lista[pos]
        lista[pos] = lista[i]
        lista[i] = aux


if __name__ == "__main__":
    lst = [-1,8,10,15,-3,7,5] 
    sort(lst) 
    print(lst)  
    lst = ["renato","Gustavo","Luiz","Matheus","Lucas","João","caio",]

    sort(lst) 
    print(lst)  
    
