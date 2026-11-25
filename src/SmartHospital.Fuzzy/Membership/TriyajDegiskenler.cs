namespace SmartHospital.FuzzyTriage
{
    public class TriyajDegiskenleri
    {
        public Degisken VucutSicakligi { get; }
        public Degisken Nabiz { get; }
        public Degisken AgriSeviyesi { get; }
        public Degisken SistolikTansiyon { get; }
        public Degisken AciliyetKatsayisi { get; }

        public TriyajDegiskenleri()
        {
            VucutSicakligi = new Degisken("VucutSicakligi", 32.0, 42.0);
            VucutSicakligi.KumeEkle(new BulanikKume("Hipotermi", 32.0, 32.0, 35.0, 36.0));
            VucutSicakligi.KumeEkle(new BulanikKume("Normal", 35.0, 36.0, 37.5, 38.0));
            VucutSicakligi.KumeEkle(new BulanikKume("HafifAtes", 37.5, 38.0, 39.0, 39.5));
            VucutSicakligi.KumeEkle(new BulanikKume("YuksekAtes", 39.0, 39.5, 42.0, 42.0));

            Nabiz = new Degisken("Nabiz", 30.0, 180.0);
            Nabiz.KumeEkle(new BulanikKume("Dusuk", 30.0, 30.0, 50.0, 65.0));
            Nabiz.KumeEkle(new BulanikKume("Normal", 55.0, 65.0, 85.0, 100.0));
            Nabiz.KumeEkle(new BulanikKume("Yuksek", 95.0, 115.0, 180.0, 180.0));

            AgriSeviyesi = new Degisken("AgriSeviyesi", 0.0, 10.0);
            AgriSeviyesi.KumeEkle(new BulanikKume("Hafif", 0.0, 0.0, 2.0, 4.0));
            AgriSeviyesi.KumeEkle(new BulanikKume("Orta", 3.0, 4.5, 5.5, 7.0));
            AgriSeviyesi.KumeEkle(new BulanikKume("Siddetli", 6.0, 8.0, 10.0, 10.0));

            SistolikTansiyon = new Degisken("SistolikTansiyon", 60.0, 220.0);
            SistolikTansiyon.KumeEkle(new BulanikKume("Dusuk", 60.0, 60.0, 85.0, 100.0));
            SistolikTansiyon.KumeEkle(new BulanikKume("Normal", 90.0, 105.0, 125.0, 135.0));
            SistolikTansiyon.KumeEkle(new BulanikKume("Yuksek", 130.0, 150.0, 220.0, 220.0));

            AciliyetKatsayisi = new Degisken("AciliyetKatsayisi", 0.0, 100.0);
            AciliyetKatsayisi.KumeEkle(new BulanikKume("Dusuk", 0.0, 0.0, 15.0, 30.0));
            AciliyetKatsayisi.KumeEkle(new BulanikKume("Orta", 20.0, 35.0, 45.0, 60.0));
            AciliyetKatsayisi.KumeEkle(new BulanikKume("Yuksek", 50.0, 65.0, 75.0, 85.0));
            AciliyetKatsayisi.KumeEkle(new BulanikKume("Kritik", 75.0, 90.0, 100.0, 100.0));
        }
    }
}