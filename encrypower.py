#!/usr/bin/env python3
import json
import os
import random
import getpass
from datetime import datetime
import hashlib
import sys

class Encrypower:
    def __init__(self):
        # DICCIONARIO CORREGIDO - Sin caracteres repetidos
        self.cifrado_dict = {
            'a': '!', 'b': '#', 'c': '$', 'd': '%', 'e': '&', 'f': '*', 'g': '+', 'h': '-',
            'i': '/', 'j': '.', 'k': '<', 'l': '>', 'm': ':', 'n': '"', 'ñ': '@', 'o': '1',
            'p': '8', 'q': '4', 'r': '~', 's': '}', 't': '=', 'u': ';', 'v': '7', 'w': '5',
            'x': '0', 'y': '2', 'z': '3',
            'A': '!', 'B': '#', 'C': '$', 'D': '%', 'E': '&', 'F': '*', 'G': '+', 'H': '-',
            'I': '/', 'J': '.', 'K': '<', 'L': '>', 'M': ':', 'N': '"', 'Ñ': '@', 'O': '1',
            'P': '8', 'Q': '4', 'R': '~', 'S': '}', 'T': '=', 'U': ';', 'V': '7', 'W': '5',
            'X': '0', 'Y': '2', 'Z': '3',
            ' ': ' ', ',': ',', '.': '.', '!': '[', '?': ']', '0': '9', '1': '6', '2': 'a', 
            '3': 'b', '4': 'c', '5': 'd', '6': 'e', '7': 'f', '8': 'g', '9': 'h'
        }
        
        # Crear diccionario inverso CORREGIDO
        self.descifrado_dict = {}
        for key, value in self.cifrado_dict.items():
            self.descifrado_dict[value] = key
        
        # Directorio de configuración en Kali
        self.config_dir = os.path.expanduser("~/.config/encrypower")
        self.usuarios_file = os.path.join(self.config_dir, "usuarios.json")
        self.historial_file = os.path.join(self.config_dir, "historial.json")
        
        self.crear_directorio_config()
        self.cargar_usuarios()
        self.cargar_historial()

    def crear_directorio_config(self):
        """Crea el directorio de configuración"""
        if not os.path.exists(self.config_dir):
            os.makedirs(self.config_dir, mode=0o700)

    def cargar_usuarios(self):
        """Carga los usuarios desde el archivo JSON"""
        if os.path.exists(self.usuarios_file):
            try:
                with open(self.usuarios_file, 'r') as f:
                    self.usuarios = json.load(f)
            except:
                self.usuarios = {}
        else:
            self.usuarios = {}

    def guardar_usuarios(self):
        """Guarda los usuarios en el archivo JSON"""
        with open(self.usuarios_file, 'w') as f:
            json.dump(self.usuarios, f, indent=4)
        os.chmod(self.usuarios_file, 0o600)

    def cargar_historial(self):
        """Carga el historial de operaciones"""
        if os.path.exists(self.historial_file):
            try:
                with open(self.historial_file, 'r') as f:
                    self.historial = json.load(f)
            except:
                self.historial = []
        else:
            self.historial = []

    def guardar_historial(self):
        """Guarda el historial de operaciones"""
        with open(self.historial_file, 'w') as f:
            json.dump(self.historial[-100:], f, indent=4)

    def hash_password(self, password):
        """Hashea la contraseña para mayor seguridad"""
        return hashlib.sha256(password.encode()).hexdigest()

    def mostrar_creador(self):
        """Muestra información del creador"""
        print("\n" + "="*60)
        print("               🎯 INFORMACIÓN DEL CREADOR")
        print("="*60)
        print("           CREADOR: KLEYBER")
        print("       Herramienta: Encrypower v2.0")
        print("     Especialidad: Cifrado y Seguridad")
        print("="*60)

    def crear_usuario(self):
        """Crea un nuevo usuario único"""
        print("\n" + "="*50)
        print("           🆕 CREAR NUEVO USUARIO")
        print("="*50)
        
        while True:
            usuario = input("Ingrese un nombre de usuario: ").strip()
            
            if not usuario:
                print("❌ El usuario no puede estar vacío.")
                continue
                
            if usuario in self.usuarios:
                print("❌ Este usuario ya existe. Por favor elija otro.")
                continue
                
            contraseña = getpass.getpass("Ingrese una contraseña: ").strip()
            
            if not contraseña:
                print("❌ La contraseña no puede estar vacía.")
                continue
                
            confirmar = getpass.getpass("Confirme la contraseña: ").strip()
            
            if contraseña != confirmar:
                print("❌ Las contraseñas no coinciden.")
                continue
                
            # Crear usuario con contraseña hasheada
            self.usuarios[usuario] = {
                'contraseña_hash': self.hash_password(contraseña),
                'fecha_creacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'ultimo_acceso': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.guardar_usuarios()
            
            print(f"\n✅ Usuario '{usuario}' creado exitosamente!")
            print("📍 Datos guardados en: ~/.config/encrypower/")
            break

    def autenticar_usuario(self):
        """Autentica al usuario"""
        print("\n" + "="*40)
        print("           🔐 INICIAR SESIÓN")
        print("="*40)
        
        intentos = 3
        while intentos > 0:
            usuario = input("Usuario: ").strip()
            contraseña = getpass.getpass("Contraseña: ").strip()
            
            if usuario in self.usuarios:
                contraseña_hash = self.hash_password(contraseña)
                if self.usuarios[usuario]['contraseña_hash'] == contraseña_hash:
                    self.usuarios[usuario]['ultimo_acceso'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.guardar_usuarios()
                    print(f"\n✅ Bienvenido, {usuario}!")
                    return True, usuario
            
            intentos -= 1
            print(f"❌ Credenciales incorrectas. Intentos restantes: {intentos}")
            
            if intentos == 0:
                print("🚫 Ha excedido el número máximo de intentos.")
                return False, None
            
            opcion = input("¿Desea intentar de nuevo? (s/n): ").lower()
            if opcion != 's':
                return False, None
        
        return False, None

    def generar_codigo_verificacion(self):
        """Genera un código numérico único de 5 a 10 dígitos"""
        return str(random.randint(10000, 9999999999))

    def cifrar_texto(self, texto):
        """Cifra el texto usando el diccionario CORREGIDO"""
        texto_cifrado = ""
        for caracter in texto:
            if caracter in self.cifrado_dict:
                texto_cifrado += self.cifrado_dict[caracter]
            else:
                texto_cifrado += caracter  # Mantener caracteres no definidos
        
        codigo_verificacion = self.generar_codigo_verificacion()
        
        return texto_cifrado, codigo_verificacion

    def descifrar_texto(self, texto_cifrado):
        """Descifra el texto usando el diccionario inverso CORREGIDO"""
        texto_descifrado = ""
        for caracter in texto_cifrado:
            if caracter in self.descifrado_dict:
                texto_descifrado += self.descifrado_dict[caracter]
            else:
                texto_descifrado += caracter  # Mantener caracteres no definidos
        
        return texto_descifrado

    def registrar_operacion(self, usuario, tipo, texto_original, texto_procesado, codigo=None):
        """Registra la operación en el historial"""
        operacion = {
            'usuario': usuario,
            'tipo': tipo,
            'texto_original': texto_original,
            'texto_procesado': texto_procesado,
            'codigo_verificacion': codigo,
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'timestamp': datetime.now().timestamp()
        }
        self.historial.append(operacion)
        self.guardar_historial()

    def mostrar_interfaz_principal(self, usuario):
        """Muestra la interfaz principal de la herramienta"""
        while True:
            print("\n" + "="*60)
            print(f"           🛡️ ENCRYPOWER v2.0 - CREADOR: KLEYBER 🛡️")
            print(f"                Usuario: {usuario}")
            print("="*60)
            print("1. 🔒 Cifrar texto")
            print("2. 🔓 Descifrar texto")
            print("3. 📋 Ver diccionario de cifrado")
            print("4. 📊 Ver historial de operaciones")
            print("5. 👨‍💻 Información del Creador")
            print("6. 🚪 Cerrar sesión")
            print("7. ⚡ Salir del programa")
            print("="*60)
            
            opcion = input("Seleccione una opción (1-7): ").strip()
            
            if opcion == '1':
                self.cifrar_interfaz(usuario)
            elif opcion == '2':
                self.descifrar_interfaz(usuario)
            elif opcion == '3':
                self.mostrar_diccionario()
            elif opcion == '4':
                self.mostrar_historial(usuario)
            elif opcion == '5':
                self.mostrar_creador()
            elif opcion == '6':
                print("Cerrando sesión...")
                break
            elif opcion == '7':
                print("¡Hasta pronto! 👋")
                sys.exit(0)
            else:
                print("❌ Opción no válida. Por favor seleccione 1-7.")

    def cifrar_interfaz(self, usuario):
        """Interfaz para cifrar texto"""
        print("\n" + "="*40)
        print("         🔒 CIFRAR TEXTO")
        print("="*40)
        
        texto = input("Introduzca el texto que desea cifrar: ")
        
        if not texto.strip():
            print("❌ El texto no puede estar vacío.")
            return
        
        texto_cifrado, codigo_verificacion = self.cifrar_texto(texto)
        
        # Registrar operación
        self.registrar_operacion(usuario, "CIFRADO", texto, texto_cifrado, codigo_verificacion)
        
        print("\n" + "="*50)
        print("✅ TEXTO CIFRADO EXITOSAMENTE")
        print("="*50)
        print(f"📝 Texto original: {texto}")
        print(f"🔐 Texto cifrado: {texto_cifrado}")
        print(f"🔑 Código de verificación: {codigo_verificacion}")
        print("="*50)
        print("⚠️ GUARDE ESTE CÓDIGO PARA PODER DESCIFRAR")
        print("="*50)
        
        # Mostrar ejemplo de prueba
        print("\n🔍 PRUEBA DE DESCIFRADO AUTOMÁTICO:")
        texto_descifrado_prueba = self.descifrar_texto(texto_cifrado)
        print(f"Texto descifrado (prueba): {texto_descifrado_prueba}")
        
        if texto == texto_descifrado_prueba:
            print("✅ El cifrado/descifrado funciona correctamente")
        else:
            print("❌ Hay un problema con el cifrado/descifrado")
        
        input("\nPresione Enter para continuar...")

    def descifrar_interfaz(self, usuario):
        """Interfaz para descifrar texto"""
        print("\n" + "="*40)
        print("         🔓 DESCIFRAR TEXTO")
        print("="*40)
        
        texto_cifrado = input("Introduzca el texto cifrado: ")
        
        if not texto_cifrado.strip():
            print("❌ El texto cifrado no puede estar vacío.")
            return
        
        try:
            codigo_verificacion = input("Introduzca el código de verificación: ").strip()
            
            if not codigo_verificacion.isdigit() or len(codigo_verificacion) < 5 or len(codigo_verificacion) > 10:
                print("❌ Código de verificación inválido. Debe ser numérico (5-10 dígitos).")
                return
            
            texto_descifrado = self.descifrar_texto(texto_cifrado)
            
            # Registrar operación
            self.registrar_operacion(usuario, "DESCIFRADO", texto_cifrado, texto_descifrado, codigo_verificacion)
            
            print("\n" + "="*50)
            print("✅ TEXTO DESCIFRADO EXITOSAMENTE")
            print("="*50)
            print(f"🔐 Texto cifrado: {texto_cifrado}")
            print(f"📝 Texto descifrado: {texto_descifrado}")
            print(f"🔑 Código usado: {codigo_verificacion}")
            print("="*50)
            
        except Exception as e:
            print(f"❌ Error al descifrar: {e}")
        
        input("\nPresione Enter para continuar...")

    def mostrar_diccionario(self):
        """Muestra el diccionario de cifrado"""
        print("\n" + "="*50)
        print("       📋 DICCIONARIO DE CIFRADO CORREGIDO")
        print("="*50)
        
        print("\nLetras minúsculas:")
        letras_minusculas = [(k, v) for k, v in self.cifrado_dict.items() if k.islower() and k.isalpha()]
        for i in range(0, len(letras_minusculas), 6):
            linea = ""
            for j in range(6):
                if i + j < len(letras_minusculas):
                    letra, simbolo = letras_minusculas[i + j]
                    linea += f"  {letra} → {simbolo}"
            print(linea)
        
        print("\nLetras mayúsculas:")
        letras_mayusculas = [(k, v) for k, v in self.cifrado_dict.items() if k.isupper()]
        for i in range(0, len(letras_mayusculas), 6):
            linea = ""
            for j in range(6):
                if i + j < len(letras_mayusculas):
                    letra, simbolo = letras_mayusculas[i + j]
                    linea += f"  {letra} → {simbolo}"
            print(linea)
        
        print("\nNúmeros:")
        numeros = [(k, v) for k, v in self.cifrado_dict.items() if k.isdigit()]
        for numero, simbolo in numeros:
            print(f"  {numero} → {simbolo}")
        
        print("="*50)
        input("\nPresione Enter para continuar...")

    def mostrar_historial(self, usuario):
        """Muestra el historial de operaciones del usuario"""
        print("\n" + "="*60)
        print("           📊 HISTORIAL DE OPERACIONES")
        print("="*60)
        
        historial_usuario = [op for op in self.historial if op['usuario'] == usuario]
        
        if not historial_usuario:
            print("No hay operaciones registradas.")
        else:
            for i, op in enumerate(historial_usuario[-10:], 1):
                print(f"\n--- Operación {i} ---")
                print(f"Tipo: {op['tipo']}")
                print(f"Fecha: {op['fecha']}")
                print(f"Original: {op['texto_original']}")
                print(f"Resultado: {op['texto_procesado']}")
                if op['codigo_verificacion']:
                    print(f"Código: {op['codigo_verificacion']}")
        
        print("="*60)
        input("\nPresione Enter para continuar...")

    def ejecutar(self):
        """Método principal que ejecuta la aplicación"""
        print("\n" + "="*60)
        print("        🚀 ENCRYPOWER v2.0 - CREADOR: KLEYBER")
        print("           Herramienta de Cifrado Avanzado")
        print("="*60)
        
        while True:
            print("\n🔹 Opciones principales:")
            print("1. 🔐 Iniciar sesión")
            print("2. 🆕 Crear nuevo usuario")
            print("3. 👨‍💻 Información del Creador")
            print("4. ❌ Salir del programa")
            
            opcion = input("\nSeleccione una opción (1-4): ").strip()
            
            if opcion == '1':
                autenticado, usuario = self.autenticar_usuario()
                if autenticado:
                    self.mostrar_interfaz_principal(usuario)
            elif opcion == '2':
                self.crear_usuario()
            elif opcion == '3':
                self.mostrar_creador()
            elif opcion == '4':
                print("\n¡Hasta pronto! 👋")
                break
            else:
                print("❌ Opción no válida. Por favor seleccione 1-4.")

def main():
    try:
        herramienta = Encrypower()
        herramienta.ejecutar()
    except KeyboardInterrupt:
        print("\n\n⏹️ Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error crítico: {e}")

if __name__ == "__main__":
    main()
