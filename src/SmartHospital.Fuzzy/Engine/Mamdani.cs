using System;
using System.Collections.Generic;

namespace SmartHospital.FuzzyTriage
{
    public class MamdaniMotoru
    {
        public TriyajDegiskenleri Degiskenler { get; }
        public List<BulanikKural> Kurallar { get; }

        public MamdaniMotoru()
        {
            Degiskenler = new TriyajDegiskenleri();
            Kurallar = new List<BulanikKural>();
            KuralTabaniniOlustur();
        }

        private void KuralTabaniniOlustur()
        {
            var sicaklikRisk = new Dictionary<string, int>
            {
                { "Normal", 0 }, { "HafifAtes", 1 }, { "YuksekAtes", 3 }, { "Hipotermi", 3 }
            };

            var nabizRisk = new Dictionary<string, int>
            {
                { "Normal", 0 }, { "Dusuk", 2 }, { "Yuksek", 2 }
            };

            var agriRisk = new Dictionary<string, int>
            {
                { "Hafif", 0 }, { "Orta", 1 }, { "Siddetli", 2 }
            };

            var tansiyonRisk = new Dictionary<string, int>
            {
                { "Normal", 0 }, { "Yuksek", 2 }, { "Dusuk", 3 }
            };

            foreach (var s in sicaklikRisk)
            {
                foreach (var n in nabizRisk)
                {
                    foreach (var a in agriRisk)
                    {
                        foreach (var t in tansiyonRisk)
                        {
                            int toplamRisk = s.Value + n.Value + a.Value + t.Value;
                            string sonuc;

                            if (toplamRisk <= 1)
                                sonuc = "Dusuk";
                            else if (toplamRisk <= 3)
                                sonuc = "Orta";
                            else if (toplamRisk <= 5)
                                sonuc = "Yuksek";
                            else
                                sonuc = "Kritik";

                            Kurallar.Add(new BulanikKural(s.Key, n.Key, a.Key, t.Key, sonuc));
                        }
                    }
                }
            }
        }

        public Dictionary<string, double> CikarimYap(
            double sicaklik, double nabiz, double agri, double sistolikTansiyon)
        {
            var sUyelik = Degiskenler.VucutSicakligi.Bulaniklastir(sicaklik);
            var nUyelik = Degiskenler.Nabiz.Bulaniklastir(nabiz);
            var aUyelik = Degiskenler.AgriSeviyesi.Bulaniklastir(agri);
            var tUyelik = Degiskenler.SistolikTansiyon.Bulaniklastir(sistolikTansiyon);

            var cikisKesmeDereceleri = new Dictionary<string, double>
            {
                { "Dusuk", 0.0 },
                { "Orta", 0.0 },
                { "Yuksek", 0.0 },
                { "Kritik", 0.0 }
            };

            foreach (var kural in Kurallar)
            {
                double uS = sUyelik[kural.Sicaklik];
                double uN = nUyelik[kural.Nabiz];
                double uA = aUyelik[kural.Agri];
                double uT = tUyelik[kural.SistolikTansiyon];

                double ateslemeGucu = Math.Min(Math.Min(uS, uN), Math.Min(uA, uT));

                if (ateslemeGucu > 0)
                {
                    cikisKesmeDereceleri[kural.AciliyetSonuc] =
                        Math.Max(cikisKesmeDereceleri[kural.AciliyetSonuc], ateslemeGucu);
                }
            }

            return cikisKesmeDereceleri;
        }
    }
}