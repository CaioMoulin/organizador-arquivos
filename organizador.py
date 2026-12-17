#!/usr/bin/env python3
"""
Organizador de Arquivos
=======================
Pega uma pasta bagunçada e separa os arquivos em subpastas por tipo
(Imagens, Documentos, Vídeos, etc.).

Por segurança, o programa começa em MODO SIMULAÇÃO: ele só MOSTRA o que
faria, sem mexer em nada. Para mover de verdade, use --executar.

Exemplos:
    python organizador.py ~/Downloads              (só simula)
    python organizador.py ~/Downloads --executar   (move de verdade)
"""

import argparse          # lê as opções digitadas no terminal
import shutil            # move arquivos
from pathlib import Path  # trabalha com caminhos de pastas/arquivos

# Dicionário: nome da pasta -> lista de extensões que vão para ela.
# Para ensinar um tipo novo ao programa, basta adicionar aqui.
CATEGORIAS = {
    "Imagens":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".odt", ".md", ".pptx", ".xlsx", ".csv"],
    "Videos":     [".mp4", ".mkv", ".avi", ".mov", ".webm"],
    "Audios":     [".mp3", ".wav", ".ogg", ".flac", ".m4a"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Codigo":     [".py", ".js", ".html", ".css", ".c", ".cpp", ".java", ".php", ".ino"],
    "Programas":  [".exe", ".msi", ".deb", ".jar", ".apk"],
}

PASTA_OUTROS = "Outros"   # para extensões que não estão na lista acima


def descobrir_categoria(arquivo: Path) -> str:
    """Devolve o nome da pasta onde o arquivo deve ficar."""
    extensao = arquivo.suffix.lower()          # ex.: "Foto.JPG" -> ".jpg"
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return PASTA_OUTROS


def destino_livre(destino: Path) -> Path:
    """
    Se já existir um arquivo com o mesmo nome no destino, cria um nome novo
    (foto.png -> foto (1).png) para NUNCA sobrescrever nada.
    """
    if not destino.exists():
        return destino

    contador = 1
    while True:
        novo = destino.with_name(f"{destino.stem} ({contador}){destino.suffix}")
        if not novo.exists():
            return novo
        contador += 1


def organizar(pasta: Path, executar: bool = False) -> dict:
    """
    Organiza os arquivos que estão diretamente dentro de 'pasta'.
    Devolve um dicionário com a contagem de arquivos por categoria.
    Se executar for False, só simula.
    """
    contagem = {}

    # sorted() deixa a ordem previsível (alfabética)
    for item in sorted(pasta.iterdir()):
        # Ignora subpastas e arquivos ocultos (que começam com ".")
        if item.is_dir() or item.name.startswith("."):
            continue

        categoria = descobrir_categoria(item)
        pasta_destino = pasta / categoria
        destino = destino_livre(pasta_destino / item.name)

        verbo = "Movido" if executar else "[simulação] Moveria"
        print(f"{verbo}: {item.name}  ->  {categoria}/{destino.name}")

        if executar:
            pasta_destino.mkdir(exist_ok=True)   # cria a subpasta se não existir
            shutil.move(str(item), str(destino))

        contagem[categoria] = contagem.get(categoria, 0) + 1

    return contagem


def mostrar_resumo(contagem: dict, executar: bool) -> None:
    """Imprime um resuminho bonito no final."""
    total = sum(contagem.values())
    print("\n" + "=" * 40)
    if total == 0:
        print("Nenhum arquivo para organizar. A pasta já está limpa!")
        return

    for categoria, qtd in sorted(contagem.items()):
        print(f"  {categoria:<12} {qtd} arquivo(s)")
    print(f"  {'TOTAL':<12} {total} arquivo(s)")

    if not executar:
        print("\nNada foi movido (modo simulação).")
        print("Rode de novo com --executar para organizar de verdade.")


def main() -> int:
    # Define quais opções o programa aceita no terminal
    leitor = argparse.ArgumentParser(description="Organiza arquivos de uma pasta por tipo.")
    leitor.add_argument("pasta", help="caminho da pasta a organizar")
    leitor.add_argument("--executar", action="store_true",
                        help="move os arquivos de verdade (sem isso, só simula)")
    opcoes = leitor.parse_args()

    pasta = Path(opcoes.pasta).expanduser()    # expanduser troca ~ pela sua pasta pessoal
    if not pasta.is_dir():
        print(f"Erro: '{pasta}' não é uma pasta válida.")
        return 1                               # 1 = terminou com erro

    contagem = organizar(pasta, opcoes.executar)
    mostrar_resumo(contagem, opcoes.executar)
    return 0


# Este "if" garante que main() só roda quando você executa o arquivo
# diretamente (e não quando outro arquivo importa as funções daqui).
if __name__ == "__main__":
    raise SystemExit(main())
