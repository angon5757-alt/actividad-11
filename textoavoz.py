import asyncio
import edge_tts

texto = "prueba de sonido 1, 2, 3"

voz = "es-MX-JorgeNeural"

async def main():
    communicate = edge_tts.Communicate(texto, voz)
    await communicate.save("pruebatranscripcion.mp3")

asyncio.run(main())

