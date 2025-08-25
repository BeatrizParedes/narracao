import asyncio
import edge_tts

# Caminho do arquivo de texto (coloque seu documento aqui)
ARQUIVO_TEXTO = "documento.txt"  # Ex: seu documento.txt com todo o texto
SAIDA_MP3 = "narracao.mp3"

# Configurações de voz
VOZ = "pt-BR-FranciscaNeural"  # pt-BR-AntonioNeural também disponível
RATE = "-5%"  # Fala mais pausada (-30% é ainda mais lenta)

async def narrar():
    # Ler o texto do arquivo
    with open(ARQUIVO_TEXTO, "r", encoding="utf-8") as f:
        texto = f.read()

    communicate = edge_tts.Communicate(texto, VOZ, rate=RATE)
    print(f"🎙️ Gerando narração em MP3: {SAIDA_MP3} ...")
    await communicate.save(SAIDA_MP3)
    print("✅ Áudio gerado com sucesso!")

if __name__ == "__main__":
    asyncio.run(narrar())
