namespace SmartHospital.FuzzyTriage
{
    public class BulanikKume
    {
        public string Ad { get; }
        public double A { get; }
        public double B { get; }
        public double C { get; }
        public double D { get; }

        public BulanikKume(string ad, double a, double b, double c, double d)
        {
            Ad = ad;
            A = a;
            B = b;
            C = c;
            D = d;
        }

        public double UyelikHesapla(double x)
        {
            if (x >= B && x <= C)
                return 1.0;

            if (x <= A || x >= D)
                return 0.0;

            if (x > A && x < B)
                return (x - A) / (B - A);

            return (D - x) / (D - C);
        }
    }
}