"""Testa as funções das skills de dados com dados fictícios e confere os resultados.

Os scripts funnel_analyzer, ts_analyzer, segmentation_runner, ab_test_analyzer e
saas_metrics do upstream chamam _demo() no bloco __main__, então os argumentos da linha
de comando são ignorados (ver SKILLS_REGISTRY.md). Por isso o teste importa as funções.
"""
import importlib.util
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent / ".claude/skills"
F = pathlib.Path(__file__).resolve().parent / "fixtures"
fails = []


def load(rel):
    """Importa um script de skill como módulo."""
    spec = importlib.util.spec_from_file_location(rel.replace("/", "_"), S / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def check(name, cond, info=""):
    """Registra o resultado de uma verificação."""
    print(("PASS " if cond else "FAIL ") + name + (f"  {info}" if info else ""))
    if not cond:
        fails.append(name)


fu = load("funnel-analysis/scripts/funnel_analyzer.py")
steps, counts = fu.load_funnel_from_csv(str(F / "funil_ficticio.csv"), "step", "users")
res = fu.analyze_funnel(steps, counts)
top = fu.biggest_opportunity(res)
check("funnel: 4 etapas lidas do CSV fictício", len(res) == 4)
check("funnel: maior perda em 'Preencheu interesse'", top["step"] == "Preencheu interesse", top["step"])

ts = load("time-series-analysis/scripts/ts_analyzer.py")
rows = ts.load_csv(str(F / "serie_ficticia.csv"), "semana", "seguidores")
trend = ts.detect_trend([r["value"] for r in rows])
check("time-series: 10 semanas lidas", len(rows) == 10)
check("time-series: tendência positiva", trend["slope"] > 0, str(trend))

ab = load("ab-test-analysis/scripts/ab_test_analyzer.py")
r = ab.analyze_binary_metric(1000, 40, 1000, 55)
check("ab-test: taxas 4,0% e 5,5% calculadas", abs(r["rate_control"] - 0.04) < 1e-9 and abs(r["rate_treatment"] - 0.055) < 1e-9)
check("ab-test: diferença de 1,5 p.p. não significativa a 5%", r["significant"] is False)
srm = ab.srm_check(1000, 1000)
check("ab-test: sem SRM em 50/50", srm["srm_detected"] is False)

sg = load("segmentation-analysis/scripts/segmentation_runner.py")
leads = [x for x in sg.load_csv(str(F / "leads_ficticios.csv")) if x["score"]]
prof = sg.profile_segments(leads, "canal", "score")
check("segmentation: perfil por canal gerado", "Instagram" in str(prof))

print(f"\n{len(fails)} falha(s)")
sys.exit(1 if fails else 0)
