"""
Testes automáticos do organizador.
Rode com:  python -m unittest test_organizador -v

Cada teste cria uma pasta temporária (que some sozinha no final),
então não mexe em nenhum arquivo seu.
"""

import tempfile
import unittest
from pathlib import Path

from organizador import descobrir_categoria, destino_livre, organizar


class TestOrganizador(unittest.TestCase):

    def test_categorias(self):
        self.assertEqual(descobrir_categoria(Path("foto.PNG")), "Imagens")   # maiúscula funciona
        self.assertEqual(descobrir_categoria(Path("aula.pdf")), "Documentos")
        self.assertEqual(descobrir_categoria(Path("coisa.xyz")), "Outros")

    def test_simulacao_nao_move(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            (pasta / "a.png").write_text("x")
            organizar(pasta, executar=False)
            self.assertTrue((pasta / "a.png").exists())      # continua no lugar
            self.assertFalse((pasta / "Imagens").exists())   # pasta nem foi criada

    def test_executar_move(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            (pasta / "a.png").write_text("x")
            (pasta / "b.mp3").write_text("x")
            (pasta / "c.xyz").write_text("x")
            contagem = organizar(pasta, executar=True)
            self.assertTrue((pasta / "Imagens" / "a.png").exists())
            self.assertTrue((pasta / "Audios" / "b.mp3").exists())
            self.assertTrue((pasta / "Outros" / "c.xyz").exists())
            self.assertEqual(sum(contagem.values()), 3)

    def test_nao_sobrescreve(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            (pasta / "Imagens").mkdir()
            (pasta / "Imagens" / "a.png").write_text("antigo")
            (pasta / "a.png").write_text("novo")
            organizar(pasta, executar=True)
            self.assertEqual((pasta / "Imagens" / "a.png").read_text(), "antigo")
            self.assertEqual((pasta / "Imagens" / "a (1).png").read_text(), "novo")

    def test_ignora_subpastas_e_ocultos(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            (pasta / "subpasta").mkdir()
            (pasta / ".oculto.txt").write_text("x")
            contagem = organizar(pasta, executar=True)
            self.assertEqual(contagem, {})
            self.assertTrue((pasta / ".oculto.txt").exists())

    def test_destino_livre(self):
        with tempfile.TemporaryDirectory() as tmp:
            livre = Path(tmp) / "novo.txt"
            self.assertEqual(destino_livre(livre), livre)


if __name__ == "__main__":
    unittest.main()
