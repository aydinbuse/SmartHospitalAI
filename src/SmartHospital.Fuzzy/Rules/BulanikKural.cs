namespace SmartHospital.FuzzyTriage
{
    public class BulanikKural
    {
        public string Sicaklik { get; }
        public string Nabiz { get; }
        public string Agri { get; }
        public string SistolikTansiyon { get; }
        public string AciliyetSonuc { get; }

        public BulanikKural(string sicaklik, string nabiz, string agri, string sistolikTansiyon, string aciliyetSonuc)
        {
            Sicaklik = sicaklik;
            Nabiz = nabiz;
            Agri = agri;
            SistolikTansiyon = sistolikTansiyon;
            AciliyetSonuc = aciliyetSonuc;
        }
    }
}