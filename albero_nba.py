import pandas as pd
import numpy as np
import Coeff_Gini as g
df = pd.read_csv('nba.csv')

#mi creo y, siccome nel file non c'è la specifica colonna con 1-0 in caso di w-l

Home_pts = df.iloc[:,5]
Away_pts = df.iloc[:,13]
Y = np.where(df.iloc[:, 5] > df.iloc[:, 13], 1, 0)
X = df.iloc[:,3:].to_numpy()

     

def best_nodo(x,y):
    colonne_casuali = np.random.choice(x.shape[1], size = 4,replace=False) # scelgo 4 tra le (x.shape[1]) colonne possibili
    percentuali = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    dizio_stat_val_gini = {}
    for n in colonne_casuali:
        valori_possibili = np.percentile(x[:,n], percentuali) #divido in 10 quantili
        valori_possibili = np.unique(valori_possibili) #prendo i valori unicinel caso tanti dati uguali diano ripetizioni dello stesso quantile
        for soglia in valori_possibili:
            Maschera_Vero = x[:,n] <= soglia
            Ramo_Vero = y[Maschera_Vero] #costruisco il ramo vero usando il boolean indexing di np
            Ramo_Falso = y[~Maschera_Vero]
            if len(Ramo_Vero) == 0 or len(Ramo_Falso) == 0:
                continue

            peso_v = len(Ramo_Vero)/len(y)
            peso_f = len(Ramo_Falso)/len(y)
            
            Gmedio = (peso_v*g.gini_coeff(Ramo_Vero)) + (peso_f*g.gini_coeff(Ramo_Falso))
            dizio_stat_val_gini[(n, soglia)] = Gmedio
        

    best_split = min(dizio_stat_val_gini, key=dizio_stat_val_gini.get) 
    
    return best_split,dizio_stat_val_gini[best_split]

#print(best_nodo(X,Y))
        

def albero(A,b,counter = 0,max_depth = 5,purezza = 10e-3):
    def prob(v):
        return np.sum(v)/len(v)
    if counter == max_depth:
        return prob(b)
    else:
        stat_soglia, Gini_prev = best_nodo(A,b)
        if Gini_prev <= purezza:
            return prob(b)
        stat = stat_soglia[0]
        soglia = stat_soglia[1]
        maschera_vero = A[:,stat] <= soglia
        A_vero = A[maschera_vero]
        b_vero = b[maschera_vero]

        A_falso = A[~maschera_vero]
        b_falso = b[~maschera_vero]

        if len(b_vero) == 0 or len(b_falso) == 0:
            return prob(b)
        
        nodo = {'statistica': stat, 'soglia':soglia,'ramo vero':albero(A_vero,b_vero,counter+1),'ramo falso':albero(A_falso,b_falso,counter+1)}
        return nodo

print(albero(X,Y))

            