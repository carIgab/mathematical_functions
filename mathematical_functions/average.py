def average (array):
    dados = sorted(array)
    n = len(array)

    if n == 0:
        return 0.0 
    
    ind_meio = n // 2 

  
    if n % 2 != 0:
        return dados[ind_meio]
  
    else:
        valor1 = dados[ind_meio - 1]
        valor2 = dados[ind_meio]
        return (valor1 + valor2) / 2
    
