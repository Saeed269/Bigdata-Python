def buildCountryList():
    file = open('./countries.csv','r',encoding='utf-8')
    dataset = file.read()
    file.close()
    
    filas = dataset.splitlines()
    encabezado, *registros = filas
    nomColumnas = encabezado.split(",")
    
    countryData = []
    
    for fila in registros:
        campoPais = fila.split(",")
        pais = {}
        
        for columna, dato in zip(nomColumnas, campoPais):
            dato = dato.strip()
            
            if columna == "GDP":
                dato = dato.replace("$","").replace(" ","").replace(",","")
                if dato == "":
                    dato = 0
                else:
                    dato = int(dato)
                    
            elif columna == "Population":
                if dato == "":
                    dato = 0
                else:
                    dato = int(dato)
                    
            elif columna == "Life expectancy":
                if dato == "":
                    dato = 0.0
                else:
                    dato = float(dato)
                    
            elif columna == "Land Area(Km2)":
                if dato == "":
                    dato = 0
                else:
                    dato = int(dato)
            
            pais[columna] = dato
        
        countryData.append(pais)
    
    return countryData