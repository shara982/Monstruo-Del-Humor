import random
import time
import sys

class MonstruoDelHumor:
    def __init__(self):
        self.vida_monstruo = 100
        self.vida_jugador = 100
        self.nivel_diversion = 0
        self.chistes_usados = []
        
        self.respuestas_monstruo = {
            "risa": [
                "¡JA JA JA! ¡Eso sí que es gracioso! ",
                "¡No puedo parar de reír! ¡Excelente chiste!",
                "¡Me has hecho reír a carcajadas! ",
            ],
            "poco": [
                "Hmm... ¿Eso era un chiste? ",
                "Meh, lo he oído mejor dicho. ",
                
            ],
            "malo": [
                "¡Qué chiste tan malo! ¡Eres un desastre contando chistes! ",
                "¿Eso es un chiste? ¡Mi abuela cuenta mejores chistes! ",
                "¡Qué horror de chiste! Me ofende que me cuentes eso. ",

            ]
        }
        
        # Palabras clave para evaluar chistes
        self.palabras_clave_buenas = [
            "gracioso", "risa", "chiste", "jaja", "ja", "jeje", "jiji", "humor",
            "divertido", "cómico", "payaso", "comedia", "broma", "chistoso",
        ]
        
        self.palabras_clave_malas = [
            "aburrido", "tonto", "soso", "malo", "horrible", "terrible",
        ]

    def mostrar_estado(self):
        """Muestra el estado actual de la batalla"""
        print("\n" + "="*60)
        print("🎭 ESTADO DE LA BATALLA DE CHISTES 🎭")
        print("="*60)
        print(f"🎪 NIVEL DE DIVERSIÓN: {self.nivel_diversion}")
        
        # Barra de vida del monstruo
        vida_monstruo_porcentaje = self.vida_monstruo / 100
        barra_monstruo = "█" * int(vida_monstruo_porcentaje * 20) + "/" * (20 - int(vida_monstruo_porcentaje * 20))
        print(f"👹 Monstruo: [{barra_monstruo}] {int(vida_monstruo_porcentaje * 100)}%")
        
        # Barra de vida del jugador
        vida_jugador_porcentaje = self.vida_jugador / 100
        barra_jugador = "█" * int(vida_jugador_porcentaje * 20) + "/" * (20 - int(vida_jugador_porcentaje * 20))
        print(f"🧑 Jugador:  [{barra_jugador}] {int(vida_jugador_porcentaje * 100)}%")
        print("="*60)

    def mostrar_chiste(self, chiste):
        """Muestra el chiste con animación"""
        print("\n" + "📢 Tu turno:")
        print("-" * 50)
        
        # Animación de escritura del chiste
        for char in chiste:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.02)
        print("\n" + "-" * 50)

    def evaluar_chiste(self, chiste):
        """Evalúa el chiste del jugador usando procesamiento de texto"""
        chiste_lower = chiste.lower()
        
        # Contar palabras clave buenas y malas
        puntos_buenos = 0
        puntos_malos = 0
        
        # Evaluar palabras clave
        for palabra in self.palabras_clave_buenas:
            if palabra in chiste_lower:
                puntos_buenos += 1
        
        for palabra in self.palabras_clave_malas:
            if palabra in chiste_lower:
                puntos_malos += 1
        
        # Evaluar características del chiste
        longitud = len(chiste)
        if longitud > 10:
            puntos_buenos += 0.5
        if longitud > 20:
            puntos_buenos += 0.5
        
        # Detectar signos de puntuación
        if "?" in chiste or "!" in chiste:
            puntos_buenos += 0.5
        
        # Si tiene más de 3 palabras, es un chiste completo
        if len(chiste.split()) > 3:
            puntos_buenos += 0.5
        
        # Detectar si tiene estructura de pregunta-respuesta (común en chistes)
        if "?" in chiste and ("," in chiste or "." in chiste):
            puntos_buenos += 1
        
        # Calcular puntuación final (0-1) - CORREGIDO: ahora la puntuación es más justa
        if puntos_buenos > puntos_malos:
            puntuacion_base = min(1.0, puntos_buenos / 5)  # Máximo 1.0
        else:
            puntuacion_base = max(0.05, 0.2 - (puntos_malos / 10))
        
        # Ajustar por nivel de diversión
        puntuacion = puntuacion_base + (self.nivel_diversion * 0.02)
        
        # Añadir aleatoriedad
        puntuacion += random.uniform(-0.2, 0.2)
        puntuacion_final = max(0.05, min(0.95, puntuacion))
        
        print(f"\n El monstruo está evaluando tu chiste...")
        time.sleep(1.5)
        
        # Decidir resultado con probabilidades más balanceadas
        rand_num = random.random()
        
        if puntuacion_final > 0.6:  # Buen chiste
            if rand_num < 0.7:  # 70% de probabilidad de risa
                return "risa"
            else:
                return "poco"
        elif puntuacion_final > 0.3:  # Chiste regular
            if rand_num < 0.3:  # 30% de risa
                return "risa"
            elif rand_num < 0.7:  # 40% de poco
                return "poco"
            else:  # 30% de malo
                return "malo"
        else:  # Mal chiste
            if rand_num < 0.1:  # 10% de risa (muy improbable)
                return "risa"
            elif rand_num < 0.3:  # 20% de poco
                return "poco"
            else:  # 70% de malo
                return "malo"

    def turno_monstruo(self):
        """El monstruo contraataca con burlas y chistes"""
        print("\n" + "👹 Turno del Monstruo:")
        print("-" * 30)
        
        # Chistes y burlas del monstruo
        ataques_monstruo = [
            "¿Cual es el ultimo pez del mar? el del-fin. JAJAJAJAJAJA",
            "¿Como se llama el hermano enfermo de hello kitty? bronquitis JAJJAJAJA",
            "Sí los zombies se deshacen con el paso del tiempo ¿zombiodegradables?",
            "¿Cómo se dice disparo en árabe? Ahí-va-la-bala.",
            "¿Cómo se llama un bumerán que no vuelve? Palo.",
            "¿Cuál es el café más peligroso del mundo? El expreso.",
            "¿Cuál es el último pez del mar? El delfín. ¡JAJAJAJAJA!",
            "¿Cómo se llama el hermano enfermo de Hello Kitty? Bronquitis. ¡JAJAJAJAJA!",
            "¿Por qué la computadora fue al médico? Porque tenía un virus.",
            "¿Qué le dice un semáforo a otro semáforo? No me mires, que me pongo rojo."
        ]
        
        ataque = random.choice(ataques_monstruo)
        print(f"👹 Monstruo: {ataque}")
        
        # El monstruo hace daño variable
        danio = random.randint(10, 25)
        self.vida_jugador -= danio
        
        # Diferentes mensajes según el daño
        if danio > 20:
            print(f" ¡El monstruo te destroza con su burla! (-{danio} HP)")
        else:
            print(f" ¡El monstruo se burla de ti! (-{danio} HP)")
        
        # Asegurar que la vida del jugador no sea negativa
        if self.vida_jugador < 0:
            self.vida_jugador = 0
        
        time.sleep(1)

    def jugar(self):
        """Función principal del juego"""
        print("\n" + "="*30)
        print("🎪 BIENVENIDO AL JUEGO DEL MONSTRUO DEL HUMOR 🎪")
        print("="*30)
        print("Un monstruo cruel y burlón te reta a una batalla de chistes...")
        print("¡Escribe el chiste que quieras y el monstruo lo evaluará!")
        print("Pero cuidado, si tu chiste es malo, ¡el monstruo se burlará cruelmente de ti!")
        print("="*60)
        print("\n📖 INSTRUCCIONES:")
        print("• Escribe tu propio chiste en el chat")
        print("• El monstruo tiene 100 HP, ¡tienes que bajarlos a 0 para ganar!")
        print("• Si tus chistes son malos, el monstruo te hará daño con sus burlas")
        print("• El nivel de diversión aumenta con chistes buenos")
        print("="*40)
        
        input("\n🎮 Presiona ENTER para comenzar la batalla...")
        
        while self.vida_monstruo > 0 and self.vida_jugador > 0:
            self.mostrar_estado()
            
            print("\n🎯 ESCRIBE TU CHISTE:")
            print("-" * 50)
            
            chiste = input("📌: ").strip()
            
            if len(chiste) < 3:
                print("❌ ¿Eso es todo? ¡Ni siquiera es un chiste completo!")
                self.vida_jugador -= 5
                if self.vida_jugador < 0:
                    self.vida_jugador = 0
                print(f" El monstruo se burla de tu pobre intento! (-5 HP)")
                continue
            
            self.mostrar_chiste(chiste)
            
            # Evaluar el chiste del jugador
            resultado = self.evaluar_chiste(chiste)
            
            if resultado == "risa":
                danio = random.randint(15, 35)
                self.vida_monstruo -= danio
                if self.vida_monstruo < 0:
                    self.vida_monstruo = 0
                mensaje = random.choice(self.respuestas_monstruo["risa"])
                print(f"\n😂 {mensaje}")
                print(f" ¡El monstruo pierde {danio} HP por reír tanto!")
                self.nivel_diversion += random.randint(1, 5)
                
            elif resultado == "poco":
                danio = random.randint(5, 15)
                self.vida_monstruo -= danio
                if self.vida_monstruo < 0:
                    self.vida_monstruo = 0
                mensaje = random.choice(self.respuestas_monstruo["poco"])
                print(f"\n😐 {mensaje}")
                print(f"¡El monstruo pierde {danio} HP!")
                self.nivel_diversion += random.randint(0, 2)
                
            else:  # "malo"
                danio = random.randint(10, 25)
                self.vida_jugador -= danio
                if self.vida_jugador < 0:
                    self.vida_jugador = 0
                mensaje = random.choice(self.respuestas_monstruo["malo"])
                print(f"\n😈 {mensaje}")
                print(f" ¡El monstruo te hace {danio} HP de daño!")
                self.nivel_diversion = max(0, self.nivel_diversion - random.randint(1, 3))
            
            # Turno del monstruo (si ambos están vivos)
            if self.vida_monstruo > 0 and self.vida_jugador > 0:
                self.turno_monstruo()
        
        # Resultado final
        self.mostrar_estado()
        print("\n" + "="*60)
        print("🏆 RESULTADO FINAL 🏆")
        print("="*60)
        
        if self.vida_jugador <= 0:
            print("\n💀 ¡El monstruo te ha humillado completamente!")
            print("😱 Sus burlas fueron demasiado para ti.")
            print(f"📊 Tu nivel de diversión final fue: {self.nivel_diversion}")
            print("😈 El monstruo se ríe de tu derrota: '¡Nunca serás gracioso!'")
        elif self.vida_monstruo <= 0:
            print("\n🎉 ¡HAS VENCIDO AL MONSTRUO DEL HUMOR! 🎉")
            print("😂 ¡El monstruo ha muerto de risa! Eres el campeón de los chistes.")
            print(f"🌟 Tu nivel de diversión final fue: {self.nivel_diversion}")
            if self.nivel_diversion > 20:
                print("🎊 ¡Eres un comediante legendario! El monstruo se arrepiente de haberte retado.")
            elif self.nivel_diversion > 10:
                print("👏 ¡Muy buen comediante! El monstruo no esperaba un rival tan fuerte.")
            else:
                print("😄 ¡Ganaste! Pero el monstruo esperaba más diversión.")
        
        print("\n🎪 ¡Gracias por jugar al Monstruo del Humor!")
        print("="*60)

if __name__ == "__main__":
    juego = MonstruoDelHumor()
    juego.jugar()