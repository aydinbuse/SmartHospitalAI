using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using YZ.Models;

namespace YZ.Controllers
{
    public class HomeController : Controller
    {
        private int NormalizeScenarioId(int? scenarioId)
        {
            var id = scenarioId.GetValueOrDefault(1);
            ViewData["ScenarioId"] = id;
            return id;
        }

        // Genel Bakış / Senaryo Seçici
        public IActionResult Index(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        // Modül 1: Ajan & PEAS
        public IActionResult Module1Peas(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        // Modül 2: Durum Uzayı & Rota
        public IActionResult Module2Navigation(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        // Modül 3: Rekabetçi Kaynak / Minimax
        public IActionResult Module3Resource(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        // Modül 4: Kural Tabanlı Çıkarım
        public IActionResult Module4Inference(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        // Modül 5: Bulanık Triyaj
        public IActionResult Module5Fuzzy(int? scenarioId)
        {
            NormalizeScenarioId(scenarioId);
            return View();
        }

        [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
        public IActionResult Error()
        {
            return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
        }
    }
}