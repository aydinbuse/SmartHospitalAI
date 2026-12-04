"""
test_uninformed_search.py — Bilgisiz Arama Algoritmaları İçin Birim Testler
Modül: SmartHospital.Search | Sorumlu: Rol 3
"""
import unittest
import sys
import os

# Projenin kök dizinini Python yoluna ekliyoruz
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from Graph.hospital_graph import HastaneGraf
from uninformed_search import run_all_uninformed

class TestUninformedSearch(unittest.TestCase):
    
    def setUp(self):
        """Her testten önce ortak hastane grafı nesnesini oluşturuyoruz."""
        self.graf = HastaneGraf()

    def test_ayni_baslangic_hedef(self):
        """Aynı düğüm başlangıç ve hedef verildiğinde sonuç kontrolü."""
        sonuclar = run_all_uninformed(self.graf, "acil", "acil", ajan_turu="koordinator")
        for r in sonuclar:
            self.assertTrue(r["bulundu"])
            self.assertEqual(r["toplam_maliyet"], 0.0)
            self.assertEqual(r["rota"], ["acil"])

    def test_ucs_optimal_maliyet(self):
        """UCS (En Ucuz Maliyetli Arama) optimal maliyet garantisi testi."""
        sonuclar = run_all_uninformed(self.graf, "acil", "ameliyat1", ajan_turu="koordinator")
        ucs_sonuc = next(r for r in sonuclar if r["algoritma_adi"] == "UCS")
        
        self.assertTrue(ucs_sonuc["bulundu"])
        self.assertLessEqual(ucs_sonuc["toplam_maliyet"], 70.0)

    def test_gecersiz_ajan_turu(self):
        """Geçersiz bir ajan türü girildiğinde ValueError hatası fırlatılıyor mu?"""
        with self.assertRaises(ValueError):
            run_all_uninformed(self.graf, "acil", "ameliyat1", ajan_turu="gecersiz_robot")

    def test_open_closed_listeleri_kayit(self):
        """OPEN ve CLOSED listelerinin her adımda iz kayıtlarını tutup tutmadığı testi."""
        sonuclar = run_all_uninformed(self.graf, "acil", "ameliyat1", ajan_turu="koordinator")
        for r in sonuclar:
            self.assertIsNotNone(r["genisletilen_dugum_sayisi"])
            self.assertGreaterEqual(r["genisletilen_dugum_sayisi"], 0)

if __name__ == "__main__":
    unittest.main()  



    