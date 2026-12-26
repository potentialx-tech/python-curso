import os, math
def Calcular_Total(l,iva):
  t=0
  for p in l:
    t=t+p
  return t*(1+iva)
def descuento(total,cupon):
  if cupon==None:
    return total
  else:
    return total*0.9
productos=[120,80.5,45]
total=Calcular_Total(productos,0.16)
print('Total con IVA:',round(total,2))
print('Con cupón:',round(descuento(total,'AHORRA10'),2))
