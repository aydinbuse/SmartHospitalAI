using System;
using System.Collections.Generic;

namespace SmartHospital.FuzzyTriage
{
    public class DilselDegisken
    {
        public string Ad { get; }
        public double MinDeger { get; }
        public double MaxDeger { get; }
        public List<BulanikKume> Kumeler { get; }

        public DilselDegisken(string ad, double minDeger, double maxDeger)
        {
            Ad = ad;
            MinDeger = minDeger;
            MaxDeger = maxDeger;
            Kumeler = new List<BulanikKume>();
        }

        public void KumeEkle(BulanikKume kume)
        {
            Kumeler.Add(kume);
        }

        public Dictionary<string, double> Bulaniklastir(double girisDegeri)
        {
            // Değer evren sınırlarının dışındaysa sınıra sabitlenir
            double sinirliDeger = Math.Clamp(girisDegeri, MinDeger, MaxDeger);
            var sonuclar = new Dictionary<string, double>();

            foreach (var kume in Kumeler)
            {
                sonuclar[kume.Ad] = kume.UyelikHesapla(sinirliDeger);
            }

            return sonuclar;
        }
    }
}