#função que retorna mais de um valor 
def  operações(n1, n2):  
    return n1 * n2, n1 + n2, n1 - n2 

produto, adição, subtração = (operações(4,2))
print(produto) 
print(adição) 
print(subtração)