import misFunciones as mf

vecNomArch = ["ECUACIONES-1.txt",
              "ECUACIONES-2.txt",
              "ECUACIONES-3.txt",
              "ECUACIONES-4.txt",
              "ECUACIONES-5.txt",
              "ECUACIONES-6.txt",
              "ECUACIONES-7.txt",
              "ECUACIONES-8.txt",
              "ECUACIONES-9.txt",
              "ECUACIONES-10.txt"]

   
cantArchivosGuardados = mf.cantArchivos()
ecuaciones = list()
while True:
    op = mf.Menu() 
    
    if(op == 'X'):
        print(f"En esta sesion se escribieron {cantArchivosGuardados.cantNuevo} archivos")
        break
    
    mf.seleccion(op,ecuaciones,vecNomArch, cantArchivosGuardados)
    
mf.GuardarCantArchivos(cantArchivosGuardados)
