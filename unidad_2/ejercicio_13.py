def crear_perfil(nombre,**datos):
    return{"nombre":nombre,**datos}
perfil=crear_perfil("Ana",ciudad="san pepe",nivel="basico")
print(perfil["nombre"],perfil["ciudad"],perfil["nivel"])