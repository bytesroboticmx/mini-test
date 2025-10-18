import os

class CompilersTest:
    def __init__(self):
        self.score = 0
        self.questions = [
            {
                "question": "1. ¿Qué es un compilador?",
                "options": [
                    "a) Un programa que ejecuta código línea por línea",
                    "b) Un programa que traduce código fuente a código máquina",
                    "c) Un programa que solo verifica errores sintácticos",
                    "d) Un programa que optimiza hardware"
                ],
                "answer": "b"
            },
            {
                "question": "2. La fase de análisis de un compilador es responsable de:",
                "options": [
                    "a) Generar código objeto",
                    "b) Verificar tipos de datos",
                    "c) Crear la tabla de símbolos y verificar sintaxis",
                    "d) Ejecutar el programa"
                ],
                "answer": "c"
            },
            {
                "question": "3. Un intérprete normalmente ejecuta programas:",
                "options": [
                    "a) Más rápido que un compilador",
                    "b) Generando código máquina previamente",
                    "c) Traduciendo línea por línea durante la ejecución",
                    "d) Solo en lenguajes de bajo nivel"
                ],
                "answer": "c"
            },
            {
                "question": "4. ¿Qué es el 'código intermedio' en compilación?",
                "options": [
                    "a) Código en lenguaje ensamblador",
                    "b) Una representación intermedia del código fuente",
                    "c) Código no optimizado",
                    "d) Código fuente incompleto"
                ],
                "answer": "b"
            },
            {
                "question": "5. Java utiliza典型mente:",
                "options": [
                    "a) Solo compilación",
                    "b) Solo interpretación",
                    "c) Compilación a bytecode y luego interpretación",
                    "d) Ejecución directa del código fuente"
                ],
                "answer": "c"
            },
            {
                "question": "6. La optimización de código ocurre principalmente en:",
                "options": [
                    "a) La fase de análisis léxico",
                    "b) La fase de síntesis del compilador",
                    "c) El enlazador (linker)",
                    "d) El cargador (loader)"
                ],
                "answer": "b"
            },
            {
                "question": "7. ¿Qué hace un enlazador (linker)?",
                "options": [
                    "a) Convierte código fuente en código objeto",
                    "b) Combina múltiples archivos objeto en un ejecutable",
                    "c) Ejecuta el programa",
                    "d) Traduce código a lenguaje ensamblador"
                ],
                "answer": "b"
            },
            {
                "question": "8. ¿Cuál es una ventaja de los intérpretes?",
                "options": [
                    "a) Mayor velocidad de ejecución",
                    "b) Detección de errores antes de la ejecución",
                    "c) Portabilidad entre plataformas",
                    "d) Menor consumo de memoria"
                ],
                "answer": "c"
            },
            {
                "question": "9. El análisis léxico se encarga de:",
                "options": [
                    "a) Verificar reglas gramaticales",
                    "b) Generar tokens",
                    "c) Optimizar bucles",
                    "d) Asignar memoria"
                ],
                "answer": "b"
            },
            {
                "question": "10. ¿Qué es JIT (Just-In-Time) compilation?",
                "options": [
                    "a) Compilación durante la ejecución del programa",
                    "b) Compilación independiente de la plataforma",
                    "c) Compilación sin optimizaciones",
                    "d) Compilación manual del código"
                ],
                "answer": "a"
            }
        ]

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def run_test(self):
        self.clear_screen()
        print("=== Test sobre Compiladores e Intérpretes ===\n")
        
        for i, q in enumerate(self.questions, 1):
            print(q["question"])
            for option in q["options"]:
                print(option)
            
            while True:
                user_answer = input("\nElige una opción (a/b/c/d): ").lower().strip()
                if user_answer in ['a', 'b', 'c', 'd']:
                    break
                print("Por favor ingresa una opción válida (a, b, c o d)")
            
            if user_answer == q["answer"]:
                self.score += 1
                print("✅ Correcto!")
            else:
                print(f"❌ Incorrecto! La respuesta correcta es {q['answer']}")
            
            input("\nPresiona Enter para continuar...")
            self.clear_screen()
        
        self.show_results()

    def show_results(self):
        print("=== Resultados ===")
        print(f"Puntuación final: {self.score}/10")
        if self.score >= 9:
            print("🎉 Excelente!")
        elif self.score >= 7:
            print("👍 Buen trabajo!")
        elif self.score >= 5:
            print("😐 Puedes mejorar")
        else:
            print("📚 Debes repasar el tema")

if __name__ == "__main__":
    test = CompilersTest()
    test.run_test()