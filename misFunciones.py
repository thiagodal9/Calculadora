import pandas as pd
import os
import math
import matplotlib.pyplot as plt
from prompt_toolkit import prompt
from prompt_toolkit.history import InMemoryHistory 

cantArchMax = 10

class cantArchivos:
    def __init__(self):
        self.cant = BajarCantArchivos()
        self.cantNuevo = 0
        self.sesion = self.cant



#/////////////////////////////////////////////////////////////////////////////////////////////////////
def pausar():
    input("\nPresione cualquier tecla para continuar...")

#/////////////////////////////////////////////////////////////////////////////////////////////////////
def suma(n1,n2):
    return (n1 + n2)

#/////////////////////////////////////////////////////////////////////////////////////////////////////
def esDigito(x):
    if(x >= '0' and x <= '9'):
        return 1
    else:
        return 0
    
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def esLetra(x):
    if((x >= 'a' and x <= 'z') or (x >= 'A' and x <= 'Z')):
        return 1
    else:
        return 0

#/////////////////////////////////////////////////////////////////////////////////////////////////////
def esNum(x):
    if(x >= 0 and x <= 9):
        return 1
    else:
        return 0
    
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def Menu():
    while True: 
        print("\n=============== M E N U ===============\n")
        print("[A] - Escribir ecuacion\n")
        print("[B] - Ver ecuaciones de esta sesion\n")
        print("[C] - Guardar y reiniciar sesion\n")
        print("[D] - Leer ecuaciones guardadas\n")
        print("[E] - Borrar ecuaciones guardadas\n")
        print("[F] - Resolver ecuaciones \n")
        print("[G] - Graficar ecuacion\n")
        print("[H] - Borrar ecuaciones de esta sesion\n")
        print("[I] - Ayuda\n")
        print("[X] - Salir\n")       
        print("\n==============================\n")
        
        op = input("\nIngrese la opcion que desea: ").upper()
        
        if op in "ABCDEFGHIX":
            break
        else:
            print("\nLa opcion ingresada no es valida, por favor vuelva a ingresar")
            pausar()
    return op
    
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def seleccion(op,ecuaciones,vecNomArch,cantArchivosGuardados):
    if(op == 'A'):
        FuncionA(ecuaciones)
        pausar()
        return True
    elif(op == 'B'):
        if(len(ecuaciones) == 0):
            print("No hay ecuaciones cargadas en esta sesion para mostrar")
        FuncionB(ecuaciones)
        pausar()
        return True
    elif(op == 'C'):
        if(len(ecuaciones) == 0):
            print("No hay ecuaciones cargadas en esta sesion para crear un archivo")
            pausar()
            return False
        FuncionC(ecuaciones,vecNomArch,cantArchivosGuardados)
        pausar()
        return True
    elif(op == 'D'):
        FuncionD(ecuaciones,vecNomArch,cantArchivosGuardados)
        pausar()
        return True
    elif(op == 'E'):
        FuncionE(cantArchivosGuardados)
        pausar()
        return True
    elif(op == 'F'):
        if(len(ecuaciones) == 0):
            print("No hay ecuaciones cargadas en esta sesion para resolver.")
            pausar()
            return False
        
        print("Elija la ecuacion que quiere resolver:")
        FuncionB(ecuaciones)
        ecuacion = int(input("Ecuacion a resolver: ")) - 1
        while True:
            if(esRangoValido(0,len(ecuaciones)-1,ecuacion)):
                break
            print("Ecuacion invalida")
            ecuacion = int(input("Por favor vuelva a ingresar la ecuacion: ")) - 1
        ecuacion = ecuaciones[ecuacion]
        
        print(f"OPCIONES DE RESOLUCION PARA LA ECUACION '{ecuacion}': \n1)Ingresar una tabla de valores\n2)Ingresar un valor y el programa le mostrara una tabla de valores con un rango de 5 valores superiores y 5 valores inferiores")
        op = int(input("Opcion elegida: "))
        while True:
            if (esRangoValido(1,2,op)):
                break
            print("ERROR: opcion invalida")
            op = int(input("Por favor vuelva a ingresar una opcion: "))
        if(op == 1): 
            valx = list()
            cantTabla = int(input("Ingrese cuantos valores quiere ingresar en la tabla: "))
            for i in range(0,cantTabla):
                
                if(('sen' in ecuacion) or ('cos' in ecuacion) or ('tan' in ecuacion)):
                    print("La ecuacion que selecciono tiene una funcion trigonometrica, los valores de x estan en:\n1)Radianes\n2)Grados")
                    op = int(input("Ingrese la unidad: "))
                    while True:
                        if(esRangoValido(1,2,op)):
                            break
                        print("ERROR: opcion invalida")
                        op = int(input("Por favor vuelva a ingresar una opcion: "))
                        
                    if(op == 1):#Esta en radianes
                        val = float(input(f"Valor N°{i+1} para la tabla: "))   
                        if('tan' in ecuacion):#La ecuacion es tangente
                            while True:
                                if not(math.isclose(math.cos(val),0.0,abs_tol= 1e-9)):
                                    break
                                print("ERROR: la funcion tangente no esta definida para ese valor.")
                                val = float(input("Por favor vuelva a ingresar un valor: "))                     
                        valx.append(val)
                        
                    elif(op == 2):#Estan en grados
                        val = int(input(f"Valor N°{i+1} para la tabla: "))
                        val = math.radians(val)
                        if('tan' in ecuacion):
                            while True:
                                if not(math.isclose(math.cos(val),0.0,abs_tol= 1e-9)):
                                    break
                                print("ERROR: la funcion tangente no esta definida para ese valor.")
                                val = float(input("Por favor vuelva a ingresar un valor: ")) 
                                val = math.radians(val)
                        valx.append(val)                                
                        
                else:
            
                    val = int(input(f"Valor N°{i+1} para la tabla: "))
                    valx.append(val)
                    
            print("RESOLUCION:")
            print("{:^12}{:^6}{:^12}".format("VALOR DE x","||","F(x)"))
            print("="*30)
            for val in valx:
                print("{:^12}{:^6}{:^12}".format(val,"||",FuncionF(ecuacion,val)))
            pausar()
            return True
        elif(op == 2):
            if(('sen' in ecuacion) or ('cos' in ecuacion) or ('tan' in ecuacion)):
                print("La ecuacion que selecciono tiene una funcion trigonometrica, los valores de x estan en:\n1)Radianes\n2)Grados")
                op = int(input("Ingrese la unidad: "))
                while True:
                    if(esRangoValido(1,2,op)):
                         break
                    print("ERROR: opcion invalida")
                    op = int(input("Por favor vuelva a ingresar una opcion: "))
                    
                if(op == 1):
                    valCentral = int(input("Ingrese el valor central del rango: "))
                elif(op == 2):
                    valCentral = int(input("Ingrese el valor central del rango: "))
                    valCentral = math.radians(valCentral)
            
            else:
                valCentral = int(input("Ingrese el valor central del rango: "))
            
            print(f"\nEcuacion: {ecuacion}")
            print("\n{:^12}{:^6}{:^12}".format("VALOR DE x","||","F(x)"))
            print("="*30)
            for val in range(valCentral-5,valCentral+6):
                if('tan' in ecuacion):
                    if(math.isclose(math.cos(val),0.0,abs_tol=1e-9)):
                        print("{:^12}{:^6}{:^12}".format(val,"||","Valor indefinido en la tangente"))
                else:    
                 print("{:^12}{:^6}{:^12}".format(val,"||",FuncionF(ecuacion,val)))
            pausar()
            return True
    elif(op == 'G'):
        if(len(ecuaciones) == 0):
            print("No hay ecuaciones cargadas en esta sesion para graficar.")
            pausar()
            return False
        
        print("Elija la funcion que quiere graficar:")
        FuncionB(ecuaciones)
        ecuacion = int(input("Opcion elegida: ")) - 1
        while True:
            if (esRangoValido(0,len(ecuaciones)-1,ecuacion)):
                break
            print("ERROR: opcion invalida")
            op = int(input("Por favor vuelva a ingresar un opcion: "))
        ecuacion = ecuaciones[ecuacion]
        FuncionG(ecuacion)    
        return True
    elif(op == 'H'):
        FuncionH(ecuaciones)
        pausar()
        return True
    elif(op == 'I'):
        FuncionI()
        pausar()
        return True
    
    else:
        return False 
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def reemplazarEcuacion(ecuaciones,indice, nEcuacion):
    ecuaciones[indice] = nEcuacion
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def mostrarEcuaciones(ecuaciones):
    for i,eq in enumerate(ecuaciones):
        print(f"{i+1}) {eq}")
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def esRangoValido(li,ls,val):
    if( li <= val <= ls):
        return True
    else:
        return False
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def esOperador(x):
    if(x in "+-/*^v"):
        return True
    else:
        return False   
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def validarEcuacionPreParentesis(ecuacion):
    esValido = "+-*/v^x0123456789()"
    i = 0
    cantC = len(ecuacion)
    
    if(esOperador(ecuacion[0])):
       if not(ecuacion[0] == '-'):
            print("Ecuacion invalida: hay un operador sin un numero antes")
            return False
    
    while(i < cantC):
        c = ecuacion[i]
        if not(c in esValido):#Si el caracter no es ni un operador, ni un numero, ni la variable, no es valida
            print(f"Ecuacion invalida: caracter inválido en la posicion {i+1} de la ecuacion")
            return False
        if(esOperador(c)):
            if((i+1) < cantC):
                pos = ecuacion[i + 1]#Me paro en el caracter siguiente al operador
                if(esOperador(pos)):
                    print("Ecuacion invalida: hay 2 operadores juntos.")
                    return False    
                if(c == '/'):
                    if(pos == '0'):
                        print("Ecuacion invalida: no se puede dividir por cero")
                        return False
            if(c == 'v'):
                if((i-2) >= 0):
                    pos = ecuacion[i - 2]
                    if(pos == '-'):
                        print("Ecuacion invalida: una raiz no puede tener orden negativo")   
                        return False 
                   
        i += 1
    return True
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def validarEcuacionParentesis(ecuacion):
    esValido = "+-*/v^x0123456789()sencostan"
    
    if(esOperador(ecuacion[0])):
        if not(ecuacion[0] == '-'):
            print("Ecuacion invalida: hay un operador sin un numero antes")
            return False       
    
    i = 0
    cantC = len(ecuacion)
    
    while(i < cantC):
        c = ecuacion[i]
           
        if not(c in esValido):#Si el caracter no es ni un operador, ni un numero, ni la variable, no es valida
            print(f"Ecuacion invalida: caracter inválido en la posicion {i+1} de la ecuacion")
            return False
        #SI el caracter es un operador
        if(esOperador(c)):
            #Si el ultimo caracter de la ecuacion es un operador
            if not((i+1) < cantC):
                print("Ecuacion invalida: hay un operador sin un numero despues")
                return False
            pos = ecuacion[i + 1]#Me paro en el caracter siguiente al operador
            #Si el caracter siguiente al operador es otro operador
            if(esOperador(pos)):
                print("Ecuacion invalida: hay 2 operadores juntos.")
                return False   
            if(c == '/'):
                if(pos == '0'):
                    print("Ecuacion invalida: no se puede dividir por cero")
                    return False
            if(c == 'v'):
                if((i-1) >= 0):
                    if not(ecuacion[i+1] == '('):
                        print("Ecuacion invalida: el contenido de la raiz se debe escribir entre parentesis")
                        return False
                    pos = ecuacion[i - 2]
                    if(pos == '-'):
                        print("Ecuacion invalida: una raiz no puede tener orden negativo")            
                        return False  
                          
            if(c == '^'):
                if not(ecuacion[i+1] == '('):
                    print("Ecuacion invalida: la base de una potencia se debe escribir entre parentesis")
                    return False

             
        #Si el caracter es un parentesis de apertura   
        if(c == '('):
            parentesisApertura = 1
            entreParentesis = i
            while not(parentesisApertura == 0):
                i+=1
                c = ecuacion[i]
                if(c == '('):
                    parentesisApertura+=1
                elif(c == ')'):
                    parentesisApertura-=1
            
            entreParentesis = ecuacion[entreParentesis+1:i]

            if(len(entreParentesis) > 0):
                if not(validarEcuacionParentesis(entreParentesis)):
                    return False
                    
            if(len(entreParentesis) <= 0):#Si el parentesis esta vacio
                print("Ecuacion invalida: hay un parentesis vacio")
                return False
            elif not(validarEcuacionParentesis(entreParentesis)):#Si dentro del parentesis hay una ecuacion no valida
                return False
                
        if(c == ')'):
            preParentesis = (ecuacion.split(')')[0])
            if not('(' in preParentesis):
                print("Ecuacion invalida: Hay un parentesis de cierre sin haber antes un parentesis de apertura")
                return False
        
        i+=1
    return True
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def validarEcuacion(ecuacion):
    
    esValido = "+-*/v^x0123456789()SsCcTt"
    
    if not('x' in ecuacion):#Debe tener una variable(x)
        print("Ecuacion invalida: La ecuacion no contiene variable")
        return False
    
    if not(ecuacion.count('(') == ecuacion.count(')')):#Si no tiene la misma cantdad de parentesis de apertura que de parentesis de cierre
        if(ecuacion.count('(') > ecuacion.count(')')):
            print("Ecuacion invalida: hay mas parentesis de apertura que de cierre")
            return False
        else:
            print("Ecuacion invalida: hay mas parentesis de cierre que de apertura")
            return False
    
    if(esOperador(ecuacion[0])):
        if not(ecuacion[0] == '-'):
            print("Ecuacion invalida: hay un operador sin un numero antes")
            return False       
    
    i = 0
    cantC = len(ecuacion)
    
    while(i < cantC):
        c = ecuacion[i]
           
        if not(c in esValido):#Si el caracter no es ni un operador, ni un numero, ni la variable, no es valida
            print(f"Ecuacion invalida: caracter inválido en la posicion {i+1} de la ecuacion")
            return False
        #SI el caracter es un operador
        if(esOperador(c)):
            #Si el ultimo caracter de la ecuacion es un operador
            if not((i+1) < cantC):
                print("Ecuacion invalida: hay un operador sin un numero despues")
                return False
            pos = ecuacion[i + 1]#Me paro en el caracter siguiente al operador
            #Si el caracter siguiente al operador es otro operador
            if(esOperador(pos)):
                print("Ecuacion invalida: hay 2 operadores juntos.")
                return False   
            if(c == '/'):
                if(pos == '0'):
                    print("Ecuacion invalida: no se puede dividir por cero")
                    return False
            if(c == 'v'):
                if((i-1) >= 0):
                    if not(ecuacion[i+1] == '('):
                        print("Ecuacion invalida: el contenido de la raiz se debe escribir entre parentesis")
                        return False
                    pos = ecuacion[i - 2]
                    if(pos == '-'):
                        print("Ecuacion invalida: una raiz no puede tener orden negativo")            
                        return False  
                          
            if(c == '^'):
                if not(ecuacion[i+1] == '('):
                    print("Ecuacion invalida: la base de una potencia se debe escribir entre parentesis")
                    return False
                
        if(c.lower() == 's'):
            if not(ecuacion[i+1].lower() == 'e' and ecuacion[i+2].lower() == 'n'):
                print(f"Ecuacion invalida: no se reconoce '{ecuacion[i:i+3]}'")
                return False
            elif not(ecuacion[i+3] == '('):
                print("Ecuacion invalida: el valor de la funcion sen() se debe escribir entre parentesis")
                return False
            else:
                i += 3
                c = ecuacion[i]
                parentesisApertura = 1
                entreParentesis = i
                while not(parentesisApertura == 0):
                    i+=1
                    c = ecuacion[i]
                    if(c == '('):
                        parentesisApertura += 1
                    if(c == ')'):
                        parentesisApertura -= 1
                entreParentesis = ecuacion[entreParentesis+1:i]
                validarEcuacionParentesis(entreParentesis)
                
                
        if(c.lower() == 'c'):
            if not(ecuacion[i+1].lower() == 'o' and ecuacion[i+2].lower() == 's'):
                print(f"Ecuacion invalida: no se reconoce '{ecuacion[i:i+3]}'")
                return False
            elif not(ecuacion[i+3] == '('):
                print("Ecuacion invalida: el valor de la funcion sen() se debe escribir entre parentesis")
                return False
            else:
                i += 3
                c = ecuacion[i]
                parentesisApertura = 1
                entreParentesis = i
                while not(parentesisApertura == 0):
                    i+=1
                    c = ecuacion[i]
                    if(c == '('):
                        parentesisApertura += 1
                    if(c == ')'):
                        parentesisApertura -= 1
                entreParentesis = ecuacion[entreParentesis+1:i]
                validarEcuacionParentesis(entreParentesis)
            
        if(c.lower() == 't'):
            if not(ecuacion[i+1].lower() == 'a' and ecuacion[i+2].lower() == 'n'):
                print(f"Ecuacion invalida: no se reconoce '{ecuacion[i:i+3]}'")
                return False        
            elif not(ecuacion[i+3] == '('):
                print("Ecuacion invalida: el valor de la funcion sen() se debe escribir entre parentesis")
                return False
            else:
                i += 3
                c = ecuacion[i]
                parentesisApertura = 1
                entreParentesis = i
                while not(parentesisApertura == 0):
                    i+=1
                    c = ecuacion[i]
                    if(c == '('):
                        parentesisApertura += 1
                    if(c == ')'):
                        parentesisApertura -= 1
                entreParentesis = ecuacion[entreParentesis+1:i]
                validarEcuacionParentesis(entreParentesis)
                               
            
        #Si el caracter es un parentesis de apertura   
        if(c == '('):
            parentesisApertura = 1
            entreParentesis = i
            while not(parentesisApertura == 0):
                i+=1
                c = ecuacion[i]
                if(c == '('):
                    parentesisApertura+=1
                elif(c == ')'):
                    parentesisApertura-=1
            
            entreParentesis = ecuacion[entreParentesis+1:i]

            if(len(entreParentesis) > 0):
                if not(validarEcuacionParentesis(entreParentesis)):
                    return False
                    
            if(len(entreParentesis) <= 0):#Si el parentesis esta vacio
                print("Ecuacion invalida: hay un parentesis vacio")
                return False
            elif not(validarEcuacionParentesis(entreParentesis)):#Si dentro del parentesis hay una ecuacion no valida
                return False
                
        if(c == ')'):
            preParentesis = (ecuacion.split(')')[0])
            if not('(' in preParentesis):
                print("Ecuacion invalida: Hay un parentesis de cierre sin haber antes un parentesis de apertura")
                return False
        
        i+=1
    return True                    

#/////////////////////////////////////////////////////////////////////////////////////////////////////
def MejoraA(ecuacion):  
    hist = InMemoryHistory()
    hist.append_string(ecuacion)
    while True:
        print(f"A ingresado la ecuacion : '{ecuacion}' ")
        op = input("Desea modificarla s/n: ").upper()

        if(op == 'S'):
            ecuacion = prompt("Edite la ecuacion: " ,history=hist)
            hist.append_string(ecuacion)
            print(f"Ecuacion nueva = '{ecuacion}' ")
        else:
            break
    
    return ecuacion
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionA(ecuaciones):
    ecuacion = input("\nIngrese una ecuacion: y = ")
    ecuacion = ecuacion.replace(" ","")#De esta manera se pueden sacar todos los espacios en una cadena
    
    while not(validarEcuacion(ecuacion)):
        ecuacion = input("Por favor vuelva a ingresar una ecuacion: y = ")
    
    #MejoraA(ecuacion)
        
    #Si esta lleno el vec
    if(len(ecuaciones) >= 10):
        print("\nEl vector de ecuaciones esta lleno, ingrese la ecuacion que quiera eliminar: ")
        
        mostrarEcuaciones(ecuaciones)
        
        while True:
            
            op = int(input("\nEcuacion a eliminar: ")) - 1
            if(esRangoValido(0,10,op)):
                break
            
            else:
                print("\nLa opcion ingresada no es valida, por favor vuelva a ingresar")
                pausar()
        
        reemplazarEcuacion(ecuaciones,op,ecuacion)
    
    #Si no esta el lleno
    else:
        ecuaciones.append(ecuacion)
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionB(ecuaciones):
    mostrarEcuaciones(ecuaciones)
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def BajarCantArchivos():
    try: 
        with open("CantidadArchivosGuardados.txt",encoding="UTF-8") as arch:
            return int(arch.readline().strip())
    except FileNotFoundError:
        return int(0)
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def GuardarCantArchivos(cantArchivosGuardados):
    with open("CantidadArchivosGuardados.txt","w",encoding="UTF-8") as arch:
        arch.writelines(str(cantArchivosGuardados.cant))
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionC(ecuaciones,vecNomArch, cantArchivosGuardados):
    
    if(cantArchivosGuardados.cant >= cantArchMax):
        n = (cantArchivosGuardados.sesion)%cantArchMax
    else:
        n = cantArchivosGuardados.cant
        cantArchivosGuardados.cant += 1
        
    with open(vecNomArch[n],"w",encoding= "UTF-8") as arch:
        for eq in ecuaciones:
            arch.write(f"{eq}\n")
    cantArchivosGuardados.cantNuevo += 1
    cantArchivosGuardados.sesion += 1
    ecuaciones.clear()
    print("Guardando Archivos...")
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionD(ecuaciones,vecNomArch, cantArchivosGuardados):
    if(cantArchivosGuardados.cant == 0):
        print("No hay archivos guardados")
        return False
    else:
        for i in range(cantArchivosGuardados.cant):
            print(vecNomArch[i])
        op = int(input("Ingrese que archivo desea cargar: ")) - 1
        while not(op in range(cantArchivosGuardados.cant)):
            op = int(input("El numero de archivo que ingreso no es valido, por vuelva a ingresar: ")) - 1
        #Bajo el archivo a ecuaciones con pandas
        try:
            if not(os.path.exists(vecNomArch[op])):
                print(f"El archivo {vecNomArch[op]} no existe")
                return False
            ecuaciones.clear()
            df = pd.read_csv(vecNomArch[op],header= None, names=['ecuacion'])
            ecuaciones.extend(df['ecuacion'].tolist())
            print(f"Bajando archivo {vecNomArch[op]}...")
            return True
        except:
            print(f"No se pudo cargar el archivo {vecNomArch[op]}")
            return False
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionE(cantArchGuardados):   
    if(cantArchGuardados.cant == 0):
        print("No hay archivos guardados")
        return False
      
    for nomArch in os.listdir(r"C:\\Users\\tdals\\Desktop\\Python\\Calculadora"):
        if(nomArch.startswith("ECUACIONES-") and nomArch.endswith(".txt")):
            try:

                if(os.path.exists(nomArch)):
                    os.remove(nomArch)  
                else:
                    print(f"El archivo {nomArch} no existe")
            
            except:
                print("No se pudo eliminar los archivos")
                return False
        
    with open("CantidadArchivosGuardados.txt","w", encoding="UTF-8") as arch:
        arch.writelines(["0"])
        
        cantArchGuardados.cant = 0
        return True
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def Operacion(x,op,y):
    if(op == '+'):
        return (int(x) + int(y))
    if(op == '-'):
        return (int(x) - int(y))
    if(op == '*'):
        return (int(x) * int(y))
    if(op == '/'):
        return (float(x) / float(y))
    if(op == '^'):
        return (math.pow(x,y))
    if(op == 'v'):
        return (math.pow(x,(1/float(y))))
    
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def cantOperadores(ecuacion):
    i = 0
    operadores = 0
    cantC = len(ecuacion)
    while(i <cantC):
        c = ecuacion[i]
        if(esOperador(c)):
            operadores+=1
        i+=1
    return operadores
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionF(ecuacion, valx):
    i = 0
    cantC = len(ecuacion)
    negativo = False
    
    while(i <= cantC):
        c = ecuacion[i]
        if(c == 'x'):#Si lo primro que encuentra es una variable
            if((i+1) == cantC):#Si la variable es lo unico que hay
                if(negativo):#Siantes habia un signo negativo
                    return (valx*-1)
                else:
                    return valx
            else:#Si hay mas cosas ademas de la variable
                i+=1
                op = ecuacion[i]
                if(negativo):
                    num1 = valx*-1
                else:
                    num1 = valx
                if(op == '('):#Si despues de la variable hay un parentesis(x(...))
                    op = '*'
                    cantParentesisApertura = ecuacion.count('(')
                    if(cantParentesisApertura == 1):#Si solo hay un parentesis en la ecuacion
                        entreParentesis = ecuacion.split('(')[1]
                        entreParentesis = entreParentesis.split(')')[0]
                        num2 = FuncionF(entreParentesis,valx)
                        
                        num1 = Operacion(num1,op,num2)
                        resto = ecuacion.split(')')[1]
                        if(len(resto)):#Si despues del parentesis la ecuacion continua
                            aux = ecuacion.find(')')
                            aux = ecuacion[0:aux+1]
                            ecuacion = ecuacion.replace(aux,str(num1))
                            return (FuncionF(ecuacion,valx))
                        else:
                            return(num1)
                            
                        
                    else:#Si hay mas de un parentesis en la ecuacion
                        parentesisApertura = 1
                        num2 = i
                        c = ecuacion[i]
                        cont = 0
                        while not(parentesisApertura == 0):
                            i+=1
                            c = ecuacion[i]
                            if(c == '('):
                                parentesisApertura+=1
                            if(c == ')'):
                                parentesisApertura-=1
                                cont+=1
                        num2 = ecuacion[num2:i+1]
                        aux = ecuacion[0:i+1]
                        num2 = FuncionF(num2,valx)
                        resto = ecuacion.split(')')[cont]
                        num1 = Operacion(num1,op,num2)
                        if(len(resto)):
                            ecuacion = ecuacion.replace(aux,str(num1))
                            return (FuncionF(ecuacion,valx))
                        else:
                            return num1
                              
                elif(op == '+' or op =='-'):#Si despues de la variable hay un signo de suma o resta
                    num2 = ecuacion[(i+1):cantC]
                    num2 = FuncionF(num2,valx)
                    return int(Operacion(num1,op,num2))
                
                elif(op == '^'):#Si despues de la variable hay un signo de potenciacion
                    num2 = ecuacion.split('(')[1]
                    num2 = num2.split(')')[0]
                    num2 = FuncionF(num2,valx)
                    return int(Operacion(num1,op,num2))
                
                elif(op == '*' or op == '/'):#Si despues de la variable hay un signo de multiplicacion o division
                    i+=1
                    c = ecuacion[i]
                    if(c == '('):#Si encuentra un parentesis
                        cantParentesisApertura = ecuacion.count('(')
                        if(cantParentesisApertura == 1):
                            entreParentesis = ecuacion.split('(')[1]
                            entreParentesis = entreParentesis.split(')')[0]
                            num2 = FuncionF(entreParentesis,valx)
                            
                            num1 = Operacion(num1,op,num2)
                            resto = ecuacion.split(')')[1]
                            if(len(resto)):
                                aux = ecuacion.find(')')
                                aux = ecuacion[0:i+1]
                                ecuacion = ecuacion.replace(aux,str(num1))
                                return (FuncionF(ecuacion,valx))
                            else:
                                return(num1)
                            
                        else:
                            parentesisApertura = 1
                            num2 = i
                            c = ecuacion[i]
                            cont = 0
                            while not(parentesisApertura == 0):
                                i+=1
                                c = ecuacion[i]
                                if(c == '('):
                                    parentesisApertura+=1
                                if(c == ')'):
                                    parentesisApertura-=1
                                    cont+=1
                            num2 = ecuacion[num2:i+1]
                            aux = ecuacion[0:i+1]
                            num2 = FuncionF(num2,valx)
                            resto = ecuacion.split(')')[cont]
                            num1 = Operacion(num1,op,num2)
                            if(len(resto)):
                                ecuacion = ecuacion.replace(aux,str(num1))
                                return (FuncionF(ecuacion,valx))
                            else:
                                return num1
                        
                    else:#Si despues del signo no hay parentesis
                            num2 = i
                            while(i < (cantC-1) and (esDigito(c) or c == 'x')):
                                i+=1
                                c = ecuacion[i]
                            if(i == (cantC-1)):#Si la ecuacion termina despues de la operacion
                                num2 = ecuacion[num2:(i+1)]
                                num2 = FuncionF(num2,valx)
                                return (Operacion(num1,op,num2))
                            elif(esOperador(c) or c == '('):#SI la ecuacion sigue despues de la operacion
                                num2 = ecuacion[num2:(i)]
                                aux = ecuacion[0:i]
                                num2 = FuncionF(num2,valx)
                                num1 = Operacion(num1,op,num2)
                                ecuacion = ecuacion.replace(aux,str(num1))
                                return (FuncionF(ecuacion,valx))        
                
                elif(esDigito(op)):#Si despues de la x hay un numero(x2..)
                    op = '*'
                    num2 = i
                    c = ecuacion[i]
                    while not((esOperador(c) or c == '(') or i >= (cantC-1)):
                        i+=1
                        c = ecuacion[i]
                    num2 = ecuacion[num2:i]
                    num2 = FuncionF(num2,valx)
                    if(i == (cantC-1)):
                        i+=1
                        return int(Operacion(num1,op,num2))                        
                    elif(esOperador(c)):#Si despues del numero hay un operador "x2+..."   
                        num1 = Operacion(num1,op,num2)
                        num2 = ecuacion[i+1:cantC]
                        num2 = FuncionF(num2,valx) 
                        return (Operacion(num1,op,num2))                
                        

                
                elif(op == 'v'):
                    num2 = ecuacion.split('(')[1]
                    num2 = num2.split(')')[0]
                    num2 = FuncionF(num2,valx)
                    if(num2 < 0):
                        print("Error: No se puede calcular la raiz de un numero negativo")
                        return False
                    return(Operacion(num2,op,num1))
                        
        if(c.lower() == 's'):#Si es sen()
            i += 3
            c = ecuacion[i]
            parentesisApertura = 1
            entreParentesis = i
            while not(parentesisApertura == 0):
                i+=1
                c = ecuacion[i]
                if(c == '('):
                    parentesisApertura+=1
                if(c == ')'):
                    parentesisApertura -=1
            entreParentesis = ecuacion[entreParentesis:i+1]
            entreParentesis = FuncionF(entreParentesis,valx)
            resto = ecuacion[i+1:cantC]
            if(len(resto)):
                num1 = math.sin(entreParentesis)
                aux = ecuacion[0:i+1]
                ecuacion = ecuacion.replace(aux,str(num1))
                return FuncionF(ecuacion,valx)
            else:
                return math.sin(entreParentesis)
        
        if(c.lower() == 'c'):#Si es cos()
            i += 3
            c = ecuacion[i]
            parentesisApertura = 1
            entreParentesis = i
            while not(parentesisApertura == 0):
                i+=1
                c = ecuacion[i]
                if(c == '('):
                    parentesisApertura+=1
                if(c == ')'):
                    parentesisApertura -=1
            entreParentesis = ecuacion[entreParentesis:i+1]
            entreParentesis = FuncionF(entreParentesis,valx)
            resto = ecuacion[i+1:cantC]
            if(len(resto)):
                num1 = math.cos(entreParentesis)
                aux = ecuacion[0:i+1]
                ecuacion = ecuacion.replace(aux,str(num1))
                return FuncionF(ecuacion,valx)
            else:
                return math.cos(entreParentesis)
        
        if(c.lower() == 't'):#Si es tan()
            i += 3
            c = ecuacion[i]
            parentesisApertura = 1
            entreParentesis = i
            while not(parentesisApertura == 0):
                i+=1
                c = ecuacion[i]
                if(c == '('):
                    parentesisApertura+=1
                if(c == ')'):
                    parentesisApertura -=1
            entreParentesis = ecuacion[entreParentesis:i+1]
            entreParentesis = FuncionF(entreParentesis,valx)
            resto = ecuacion[i+1:cantC]
            if(len(resto)):
                num1 = math.tan(entreParentesis)
                aux = ecuacion[0:i+1]
                ecuacion = ecuacion.replace(aux,str(num1))
                return FuncionF(ecuacion,valx)
            else:
                return math.tan(entreParentesis)
                                        
        if(esDigito(c)):#Si lo primero que encuentra es un numero
            while(esDigito(c) and i < (cantC-1)):
                i += 1 
                c = ecuacion[i]
            if (esDigito(c)):
                return int(ecuacion)
            
            num1 = ecuacion[0:(i)]
            if(esOperador(c)):#Si despues del numero hay un operador(2+...)
                op = c
                if(op == '*' or op =='/'):#Si el operador es * ó / (2*... ó 2/...)
                    i+=1
                    c = ecuacion[i]
                    if(c == '('):#Si encuentra un parentesis
                        cantParentesisApertura = ecuacion.count('(')
                        if(cantParentesisApertura == 1):
                            entreParentesis = ecuacion.split('(')[1]
                            entreParentesis = entreParentesis.split(')')[0]
                            num2 = FuncionF(entreParentesis,valx)
                            
                            num1 = Operacion(num1,op,num2)
                            resto = ecuacion.split(')')[1]
                            if(len(resto)):
                                aux = ecuacion.find(')')
                                aux = ecuacion[0:i+1]
                                ecuacion = ecuacion.replace(aux,str(num1))
                                return (FuncionF(ecuacion,valx))
                            else:
                                return(num1)
                            
                        else:
                            parentesisApertura = 1
                            num2 = i
                            c = ecuacion[i]
                            cont = 0
                            while not(parentesisApertura == 0):
                                i+=1
                                c = ecuacion[i]
                                if(c == '('):
                                    parentesisApertura+=1
                                if(c == ')'):
                                    parentesisApertura-=1
                                    cont+=1
                            num2 = ecuacion[num2:i+1]
                            aux = ecuacion[0:i+1]
                            num2 = FuncionF(num2,valx)
                            resto = ecuacion.split(')')[cont]
                            num1 = Operacion(num1,op,num2)
                            if(len(resto)):
                                ecuacion = ecuacion.replace(aux,str(num1))
                                return (FuncionF(ecuacion,valx))
                            else:
                                return num1
                    
                    else:
                        num2 = ecuacion[i:cantC]
                        num2 = FuncionF(num2,valx)
                        return(Operacion(num1,op,num2))
                                  
                elif(op == 'v'):#Si lo que encuentra es una raiz(2v(...))
                    orden = num1
                    i+=1
                    c = ecuacion[i]
                    cantParentesisApertura = ecuacion.count('(')
                    if(cantParentesisApertura == 1):
                        raiz = ecuacion.split('(')[1]
                        raiz = raiz.split(')')[0]
                        raiz = FuncionF(raiz,valx)   
                    else:
                        i += 1
                        num2 = i
                        c = ecuacion[i]
                        while not(cantParentesisApertura == 0):
                            i += 1
                            c = ecuacion[i]
                            if(c == ')'):
                                cantParentesisApertura -= 1
                                
                        entreParentesis = ecuacion[num2:i]
                        raiz = FuncionF(entreParentesis,valx)                                        

                    return(Operacion(raiz,op,orden))       
                    
                elif(op == '+' or op =='-' or op == '^'):#Si lo que encuentra es + , - ó ^
                    num2 = ecuacion[(i+1):cantC]
                    num2 = FuncionF(num2,valx)
                    return int(Operacion(num1,op,num2))
                
            elif(c == 'x'):#si despues del primer numero encuentra una variable
                op = '*'#Si es 2x = 2*x
                if(i == (cantC-1)):
                    return int(Operacion(num1,op,valx))
                else:
                    i+=1
                    c = ecuacion[i]
                    num1 = int(Operacion(num1,op,valx))
                    if(esOperador(c)):
                        op = c
                        num2 = ecuacion.split(op)[1]
                        num2 = FuncionF(num2,valx)
                        return int(Operacion(num1,op,num2))
                    elif(c == '('):#Si despues de la x hay un parentesis "2x(...)..."
                        op = '*'
                        cantParentesisApertura = ecuacion.count('(')
                        if(cantParentesisApertura == 1):
                            num2 = ecuacion.split('(')[1]
                            num2 = num2.split(')')[0]
                            num2 = FuncionF(num2,valx)
                            
                        else:
                            num2 = i+1
                            c = ecuacion[i]
                            while not(cantParentesisApertura == 0):
                                i += 1
                                c = ecuacion[i]
                                if(c == ')'):
                                    cantParentesisApertura -= 1
                                    
                            entreParentesis = ecuacion[num2:i]
                            num2 = FuncionF(entreParentesis,valx)   
                        num1 = Operacion(num1,op,num2)     
                        resto = ecuacion.split(')')[cantParentesisApertura]
                        if(len(resto)):
                            i = ecuacion.rfind(')') + 1
                            op = ecuacion[i]
                            num2 = ecuacion[i+1:cantC] 
                            num2 = FuncionF(num2,valx)
                            return Operacion(num1,op,num2)
                        else:
                            return num1                      
                        
                
            elif(c == '('):#Si despues del primer numero encuentra un parentesis
                    op = '*'
                    cantParentesisApertura = ecuacion.count('(')
                    if(cantParentesisApertura == 1):
                        entreParentesis = ecuacion.split('(')[1]
                        entreParentesis = entreParentesis.split(')')[0]
                        num2 = FuncionF(entreParentesis,valx)
                        
                        num1 = Operacion(num1,op,num2)
                        resto = ecuacion.split(')')[1]
                        if(len(resto)):
                            aux = ecuacion.find(')')
                            aux = ecuacion[0:i+1]
                            ecuacion = ecuacion.replace(aux,str(num1))
                            return (FuncionF(ecuacion,valx))
                        else:
                            return(num1)
                            
                        
                    else:
                        parentesisApertura = 1
                        num2 = i
                        c = ecuacion[i]
                        cont = 0
                        while not(parentesisApertura == 0):
                            i+=1
                            c = ecuacion[i]
                            if(c == '('):
                                parentesisApertura+=1
                            if(c == ')'):
                                parentesisApertura-=1
                                cont+=1
                        num2 = ecuacion[num2:i+1]
                        aux = ecuacion[0:i+1]
                        num2 = FuncionF(num2,valx)
                        resto = ecuacion.split(')')[cont]
                        num1 = Operacion(num1,op,num2)
                        if(len(resto)):
                            ecuacion = ecuacion.replace(aux,str(num1))
                            return (FuncionF(ecuacion,valx))
                        else:
                            return num1                               
                
                #return(Operacion(num1,op,num2))
        elif(c == '-'):#Si lo primero que encuentra es un signo negativo
            i += 1
            c = ecuacion[i]
            negativo = True
                
        elif(c == '('):#Si lo primero que encuentra es un parentesis
            if(negativo):
                return (-1*ResolverParentesis(ecuacion,valx))
            else:
                return ResolverParentesis(ecuacion,valx)
            
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def ResolverParentesis(ecuacion, valx):#Si en algun momento deja de funcionar, reemplazar el llamado a la funcion por el contenido
    cantParentesisApertura = ecuacion.count('(')
    if(cantParentesisApertura == 1):#Si solamente hay un parentesis en la ecuacion
            num1 = ecuacion.split('(')[1]
            num1 = num1.split(')')[0]
            resto = ecuacion.split(')')[1]
            if(len(resto)):
                num1 = FuncionF(num1,valx)
                aux=ecuacion.find(')')+1
                aux = ecuacion[0:aux]
                ecuacion = ecuacion.replace(aux,str(num1))
                return(FuncionF(ecuacion,valx))
            else:
                return(FuncionF(num1,valx))
                
    else:#si hay mas de uno
        i = 0
        c = ecuacion[i]
        parentesisApertura = 1
        while not(parentesisApertura == 0):
            i+=1
            c = ecuacion[i]
            if(c == '('):
                parentesisApertura+=1
            if(c == ')'):
                 parentesisApertura-=1
                 cantParentesisApertura-=1
        num1 = ecuacion[1:i]
        if(cantParentesisApertura > 0):#Si es mayor que uno significa que hay mas de un parentesis
            aux = ecuacion[0:i+1]
            num1 = FuncionF(num1,valx)
            ecuacion = ecuacion.replace(aux,str(num1))
            return(FuncionF(ecuacion,valx))
        else:
            return (FuncionF(num1,valx))
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionG(ecuacion):
    valX = list(range(-5,6))
    valY = [FuncionF(ecuacion,x) for x in valX]
    plt.plot(valX,valY,marker='D',mfc="k",mew=0,ms = 7.5,lw= 2.5, c='r')
    plt.grid(True, linestyle="-",color="black",linewidth=0.4)
    plt.ylabel("F(x)")
    plt.xlabel("x")
    plt.axvline(0,color="black",linewidth=1)
    plt.axhline(0,color="black",linewidth=1)
    plt.title("Grafica de la funcion")
    plt.savefig("Grafico.png")
    plt.show()
    return True
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionH(ecuaciones):
    ecuaciones = ecuaciones.clear()
#/////////////////////////////////////////////////////////////////////////////////////////////////////
def FuncionI():   
    print("OPCION A: Con esta opcion puedde ingresar una ecuacion. La ecuacion debe contener una variable (x).\nLas potencias se escriben con el simbolo '^'(ejemplo: dos(2) elevado a la x = 2^(x)).\nLas raices con 'v'(ejemplo: raiz cubica(orden de la raiz : 3) de 8 = 3v(8)).\nLas funciones 'seno' se ingresan como 'sen' (ej: seno de x = sen(x))\nLas funciones 'coseno' se ingresan como 'cos' (ej: coseno de x = cos(x))\nLas funciones 'tangente' se ingresan como 'tan' (ej: tangente de x = tan(x)) \nSe pueden ingresar un maximo de 10 ecuaciones en cada sesion, si ya hay 10 ecuaciones cargadas debera eligir una para reemplazar al momento de agregar una nueva\nOPCION B: Esta opcion le muestra las ecuaciones actuales que hay en la sesion\nOPCION C: Esta opcion le permite guardar las ecuaciones actuales de la sesion en un archivo de ecuaciones(ECUACIONES-N.txt) en el disco de la PC\nOPCION D: Esta opcion le permite cargar las ecuacion de cualquier archivo de ecuaciones(ECUACIONES-N.txt) que haya en el disco de la PC. Dichas ecuaciones pisaran a las ecuaciones que habia anteriormente en la sesion \nOPCION E: Esta opcion elimina a todos los archivos de ecuaciones(ECUACIONES-N.txt) que esten almacenados en el disco de la PC \nOPCION F:Esta opcion le permite elegir una ecuacion de las actuales en la sesion y resolverla eligiendo un valor puntual o ingresando un rango de valores \nOPCION G:Esta opcion le muestra el grafico de la ecuacion que elija entre las actuales en la sesion y ademas guarda un archivo .png en la Pc con dicho grafico\nOPCION H: Esta opcion le permite eliminar las ecuaciones cargadas en la sesion actual\nOPCION X:Esta opcion cierra el programa guradando la cantida de archivos de ecuaciones(ECUACIONES-N.txt) que hay en la PC \n")
 
    
     
               
            
            
            
            
              
                
                            
        