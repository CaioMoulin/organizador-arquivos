# 🗂️ Organizador de Arquivos

Script em **Python** que arruma uma pasta bagunçada (como a de *Downloads*), separando os arquivos em subpastas por tipo: `Imagens`, `Documentos`, `Videos`, `Audios`, `Compactados`, `Codigo`, `Programas` e `Outros`.

## 🛡️ Seguro por padrão

- **Modo simulação:** sem opções extras, o programa só *mostra* o que faria. Nada é movido.
- **Nunca sobrescreve:** se já existir `foto.png` no destino, o novo vira `foto (1).png`.
- Ignora subpastas e arquivos ocultos.

## ▶️ Como usar

Precisa do Python 3.8 ou mais novo. Não precisa instalar nada extra.

```bash
# 1) Simular (não mexe em nada)
python organizador.py CAMINHO_DA_PASTA

# 2) Organizar de verdade
python organizador.py CAMINHO_DA_PASTA --executar
```

Exemplo de saída:

```
[simulação] Moveria: foto.png  ->  Imagens/foto.png
[simulação] Moveria: aula.pdf  ->  Documentos/aula.pdf

========================================
  Documentos   1 arquivo(s)
  Imagens      1 arquivo(s)
  TOTAL        2 arquivo(s)

Nada foi movido (modo simulação).
```

> 💡 Dica: teste primeiro numa pasta de exemplo, não na sua pasta importante.

## ✅ Testes

```bash
python -m unittest test_organizador -v
```

Os testes usam pastas temporárias, então não tocam nos seus arquivos.

## 🧰 Tecnologias

Python 3 · bibliotecas padrão: `pathlib`, `shutil`, `argparse`, `unittest`

## 📚 O que aprender lendo o código

- **Dicionários e listas** (`CATEGORIAS`) para guardar regras
- **Funções** pequenas, cada uma com uma tarefa
- **`pathlib.Path`** para lidar com pastas e arquivos
- **Laços** (`for`, `while`) e condições (`if`)
- **`argparse`** para criar um programa de terminal com opções
- **`if __name__ == "__main__"`** — por que isso existe
- **Testes automáticos** com `unittest` e pastas temporárias

## ✏️ Como personalizar

Para ensinar uma extensão nova, adicione-a na lista certa de `CATEGORIAS` no começo do `organizador.py`.
