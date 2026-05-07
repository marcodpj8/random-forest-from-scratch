import csv



class squadra:
    def __init__(self,dizionario_statistiche):
        for (chiave,valore) in dizionario_statistiche.items():
            setattr(self,chiave,valore)
    def __repr__(self):
        nome = getattr(self,'Team','squadra sconosciuta')
        return f"<Oggetto Squadra: {nome}>"


nome_file = 'squadre.csv'

lista_squadre = []

with open(nome_file,mode='r',encoding='utf-8') as file_csv:
    lettore = csv.DictReader(file_csv)
    for riga in lettore:
      nuova_squadra = squadra(riga)
      lista_squadre.append(nuova_squadra)

    print("Squadre caricate punti:")
    for i in lista_squadre:
        print("punti segnati ",i.Team," : ", i.PTS)