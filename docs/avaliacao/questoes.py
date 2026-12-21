"""Prova de avaliação: Economia Matemática, Aulas 1 a 5.

Mestrado em Economia Aplicada. 9 questões, 20 valores, versão individual por aluno.
Cada questão traz o campo "aula" (1 a 5), usado nos testes para garantir que todas as aulas
são cobertas em todas as versões.

Regras deste ficheiro:
  * gerar_prova(seed) é determinista: a mesma semente dá sempre a mesma prova.
  * cada questão: id, aula, tipo ('numerico' | 'escolha' | 'aberta'), pontos, enunciado,
    resolucao (só para o professor), params (para testes) e a resposta certa
    (nunca vai ao aluno; o app só mostra id, tipo, pontos, enunciado, opcoes).
"""
import hashlib
import random

TITULO = "Economia Matemática: prova de avaliação (Aulas 1 a 5)"
PONTOS_TOTAL = 20.0


def semente(email, sal):
    texto = f"{sal}|{email.strip().lower()}".encode()
    return int(hashlib.sha256(texto).hexdigest(), 16) % (2 ** 32)


# ----------------------------------------------------------------- formatação
def _n(x):
    """Número em texto, com vírgula decimal."""
    return f"{x:.4f}".rstrip("0").rstrip(".").replace(".", ",")


def _m(x):
    """Número dentro de fórmula LaTeX (vírgula decimal sem espaço)."""
    return _n(x).replace(",", "{,}")


def _sinal(x):
    """' + 3' ou ' - 3' (para fórmulas)."""
    return f" + {_m(x)}" if x >= 0 else f" - {_m(-x)}"


def _termo(c, v):
    """' + 3P' ou ' - P' (coeficiente 1 omitido)."""
    a = abs(c)
    return (" + " if c >= 0 else " - ") + ("" if a == 1 else _m(a)) + v


# ============================================================ Q1 (Aula 1)
def _q1(rnd):
    r1 = rnd.randint(3, 12)
    g = rnd.randint(4, 12)
    r2 = r1 + g
    s, pr = r1 + r2, r1 * r2
    enun = ("O lucro de uma empresa, em milhares de CVE, é $\\pi(Q) = -Q^2 + %dQ - %d$, em que $Q$ é o "
            "número de unidades produzidas (um inteiro não negativo). Para quantos valores inteiros de $Q$ "
            "o lucro é estritamente positivo?" % (s, pr))
    res = ("$\\pi(Q) = -(Q-%d)(Q-%d)$: as raízes são $%d$ e $%d$ (limiares de rendibilidade). Quadro de sinais: "
           "o lucro é positivo apenas entre as raízes, isto é, para $%d < Q < %d$. Os inteiros são "
           "$%d, \\dots, %d$, ou seja, $%d - %d - 1 = %d$ valores."
           % (r1, r2, r1, r2, r1, r2, r1 + 1, r2 - 1, r2, r1, g - 1))
    return {"id": "q1", "aula": 1, "tipo": "numerico", "pontos": 2.0, "enunciado": enun,
            "correta": g - 1, "tol_abs": 0.0, "tol_rel": 0.0, "resolucao": res,
            "params": {"r1": r1, "r2": r2, "s": s, "pr": pr}}


# ============================================================ Q2 (Aula 1)
def _q2(rnd):
    while True:
        n = rnd.choice([5, 6, 8, 10, 12])
        i = rnd.choice([2, 3, 4, 5])
        if n > i:
            break
    resp = ((1 + n / 100) / (1 + i / 100) - 1) * 100
    enun = ("O salário nominal de um trabalhador sobe %d%% num ano em que a inflação é de %d%%. Qual é o "
            "crescimento real **exato** do salário, em %%? (Indica o resultado com duas casas decimais.)" % (n, i))
    res = ("Deflacionar: o crescimento real é $\\dfrac{1+%s}{1+%s} - 1 = \\dfrac{%s}{%s} - 1 \\approx %s\\%%$. "
           "A aproximação $%d - %d = %d\\%%$ só é boa quando as taxas são pequenas."
           % (_m(n / 100), _m(i / 100), _m(1 + n / 100), _m(1 + i / 100), _m(round(resp, 2)), n, i, n - i))
    return {"id": "q2", "aula": 1, "tipo": "numerico", "pontos": 2.0, "enunciado": enun,
            "correta": round(resp, 4), "tol_abs": 0.011, "tol_rel": 0.0, "resolucao": res,
            "params": {"n": n, "i": i}}


# ============================================================ Q3 (Aula 2)
def _q3(rnd):
    while True:
        b, d = rnd.randint(1, 4), rnd.randint(1, 4)
        t, c = rnd.randint(4, 12), rnd.randint(5, 30)
        Pt = rnd.randint(15, 45)
        a = Pt * (b + d) - c - d * t
        Qt = a - b * Pt
        if a > 0 and Qt >= 10:
            break
    receita = t * Qt
    enun = ("No mercado do peixe fresco, a procura é $Q_d = %s$ e a oferta é $Q_s = -%d + %s(P - t)$, "
            "em que $t = %d$ CVE é um imposto por unidade pago pelos produtores. Calcula a receita fiscal total, "
            "$t \\cdot Q^*$, onde $Q^*$ é a quantidade de equilíbrio com imposto."
            % (_m(a) + _termo(-b, "P"), c, ("" if d == 1 else str(d)), t))
    res = ("Igualando: $%d - %dP = -%d + %s(P - %d) \\iff %d = %dP \\iff P^* = %d$ (o preço que os consumidores "
           "pagam). Então $Q^* = %d - %d\\cdot %d = %d$ e a receita fiscal é $t\\,Q^* = %d\\cdot %d = %d$ CVE."
           % (a, b, c, ("" if d == 1 else str(d)), t, a + c + d * t, b + d, Pt, a, b, Pt, Qt, t, Qt, receita))
    return {"id": "q3", "aula": 2, "tipo": "numerico", "pontos": 2.5, "enunciado": enun,
            "correta": receita, "tol_abs": 0.0, "tol_rel": 0.0, "resolucao": res,
            "params": {"a": a, "b": b, "c": c, "d": d, "t": t}}


# ============================================================ Q4 (Aula 3)
def _q4(rnd):
    while True:
        P1, P2 = rnd.randint(8, 30), rnd.randint(8, 30)
        b1, d1, b2, d2 = (rnd.randint(1, 4) for _ in range(4))
        e1, e2 = rnd.randint(1, 2), rnd.randint(1, 2)
        c1, c2 = rnd.randint(5, 20), rnd.randint(5, 20)
        A11, A12, A21, A22 = b1 + d1, -e1, -e2, b2 + d2
        D = A11 * A22 - A12 * A21
        k1, k2 = A11 * P1 + A12 * P2, A21 * P1 + A22 * P2
        a1, a2 = k1 - c1, k2 - c2
        if D > 0 and a1 > 0 and a2 > 0:
            break
    D1 = k1 * A22 - A12 * k2
    enun = ("Os mercados do peixe (1) e do frango (2) estão ligados. Com preços $P_1$ e $P_2$: "
            "$$Q_1^d = %s,\\quad Q_1^s = %s,\\qquad Q_2^d = %s,\\quad Q_2^s = %s.$$ "
            "Escreve as condições de equilíbrio na forma matricial $A\\mathbf{p} = \\mathbf{k}$ e calcula $P_1^*$ "
            "pela regra de Cramer."
            % (_m(a1) + _termo(-b1, "P_1") + _termo(e1, "P_2"), _m(-c1) + _termo(d1, "P_1"),
               _m(a2) + _termo(e2, "P_1") + _termo(-b2, "P_2"), _m(-c2) + _termo(d2, "P_2")))
    res = ("Equilíbrio em cada mercado: $%dP_1 - %dP_2 = %d$ e $-%dP_1 + %dP_2 = %d$, isto é "
           "$A = %s$, $\\mathbf{k} = %s$. $D = \\det A = %d\\cdot %d - (-%d)(-%d) = %d$ e "
           "$D_1 = \\det%s = %d$, logo $P_1^* = D_1/D = %d/%d = %d$."
           % (A11, e1, k1, e2, A22, k2, _mat([[A11, A12], [A21, A22]]), _mat([[k1], [k2]]),
              A11, A22, e1, e2, D, _mat([[k1, A12], [k2, A22]]), D1, D1, D, P1))
    return {"id": "q4", "aula": 3, "tipo": "numerico", "pontos": 2.5, "enunciado": enun,
            "correta": P1, "tol_abs": 0.0, "tol_rel": 0.0, "resolucao": res,
            "params": {"a1": a1, "b1": b1, "e1": e1, "c1": c1, "d1": d1,
                       "a2": a2, "b2": b2, "e2": e2, "c2": c2, "d2": d2, "P1": P1, "P2": P2}}


def _mat(m):
    return (r"\begin{pmatrix}"
            + r" \\ ".join(" & ".join(str(x) for x in linha) for linha in m)
            + r"\end{pmatrix}")


# ============================================================ Q5 (Aula 4)
def _q5(rnd):
    a = rnd.randint(1, 6)
    r = rnd.choice([x for x in range(-5, 9) if x not in (0, a, -a)])
    B, C = -(a + r), a * r
    num = "x^2" + _sinal(B) + "x" + _sinal(C)
    enun = ("Calcula $\\displaystyle\\lim_{x\\to " + str(a) + "}\\frac{" + num
            + "}{x - " + str(a) + "}$.")
    res = ("Substituindo $x=%d$ dá $0/0$: indeterminação. Fatorizando, $%s=(x-%d)(x%s)$; "
           "simplifica-se $x-%d$ e o limite é $%d-(%d)=%d$."
           % (a, num, a, _sinal(-r), a, a, r, a - r))
    return {"id": "q5", "aula": 4, "tipo": "numerico", "pontos": 2.0, "enunciado": enun,
            "correta": a - r, "tol_abs": 0.0, "tol_rel": 0.0, "resolucao": res,
            "params": {"a": a, "B": B, "C": C}}


# ============================================================ Q6 (Aula 5)
def _q6(rnd):
    while True:
        s = rnd.choice([2, 4, 5, 10])
        m = rnd.choice([1, 2, 3])
        b = rnd.choice([0.1, 0.2, 0.25, 0.5])
        P0 = rnd.choice([100, 120, 150])
        A = 2 * s * m
        Q0 = A * s
        if 2 * b * Q0 <= P0 - 10:
            break
    L0 = s * s
    dRdQ = P0 - 2 * b * Q0
    corr = round(dRdQ * m, 4)
    enun = ("Numa conserveira, $L$ trabalhadores produzem $Q(L)=" + str(A) + "\\sqrt{L}$ kg "
            "de conservas por dia. O preço pago pelo mercado é $p(Q)=" + str(P0) + " - "
            + _m(b) + "Q$ CVE/kg, logo a receita é $R(Q)=(" + str(P0) + " - " + _m(b)
            + "Q)\\,Q$. Usando a regra da cadeia, calcula $\\dfrac{dR}{dL}$ em $L=" + str(L0)
            + "$ (CVE por trabalhador adicional).")
    res = ("$Q(%d)=%d\\sqrt{%d}=%d$ kg e $Q'(L)=\\dfrac{%d}{2\\sqrt{L}}$, logo $Q'(%d)=%d$. "
           "$R'(Q)=%d-%sQ$, logo $R'(%d)=%s$. Regra da cadeia: "
           "$\\dfrac{dR}{dL}=R'(Q)\\cdot Q'(L)=%s\\times %d=%s$ CVE por trabalhador."
           % (L0, A, L0, Q0, A, L0, m, P0, _m(2 * b), Q0, _m(dRdQ), _m(dRdQ), m, _m(corr)))
    return {"id": "q6", "aula": 5, "tipo": "numerico", "pontos": 2.5, "enunciado": enun,
            "correta": corr, "tol_abs": 0.01, "tol_rel": 0.0, "resolucao": res,
            "params": {"A": A, "P0": P0, "b": b, "L0": L0}}


# ============================================================ Q7 (Aula 5)
def _q7(rnd):
    while True:
        a = rnd.choice([1200, 1500, 1850, 2000])
        b = rnd.choice([2, 3, 4, 5])
        pmax = int(0.75 * a / b) // 10 * 10
        P0 = rnd.randrange(50, pmax + 1, 10)
        Q0 = a - b * P0
        eps = -b * P0 / Q0
        if 0.3 <= abs(eps) <= 4:
            break
    bem, un = rnd.choice([("pescado fresco", "kg"), ("água engarrafada", "litros"),
                          ("queijo de cabra", "kg"), ("pão", "unidades")])
    enun = ("Num mercado local de %s, a procura diária é $Q=%d-%dP$ (%s por dia; $P$ em CVE). "
            "Calcula a elasticidade pontual da procura em relação ao preço em $P=%d$. "
            "Indica o resultado com sinal e duas casas decimais." % (bem, a, b, un, P0))
    res = ("$Q'(P)=-%d$ e $Q(%d)=%d-%d\\times%d=%d$. "
           "$\\varepsilon=Q'(P)\\dfrac{P}{Q}=-%d\\times\\dfrac{%d}{%d}\\approx %s$. "
           "Procura %s (|ε| %s 1)."
           % (b, P0, a, b, P0, Q0, b, P0, Q0, _m(round(eps, 2)),
              "elástica" if abs(eps) > 1 else "inelástica", ">" if abs(eps) > 1 else "<"))
    return {"id": "q7", "aula": 5, "tipo": "numerico", "pontos": 2.0, "enunciado": enun,
            "correta": round(eps, 4), "tol_abs": 0.011, "tol_rel": 0.0, "resolucao": res,
            "params": {"a": a, "b": b, "P0": P0}}


# ===================================================== tarifa (Q8, Aula 4)
def _tarifa(rnd):
    variante = rnd.choice(["marginal", "global"])
    if rnd.random() < 0.5:
        u, bem = "kWh", "eletricidade"
        p1, dp, L = rnd.choice([20, 25, 30]), rnd.choice([5, 10]), rnd.choice([40, 60, 80, 100])
    else:
        u, bem = "m³", "água"
        p1, dp, L = rnd.choice([150, 200, 250]), rnd.choice([50, 100, 150]), rnd.choice([8, 10, 12, 15])
    return {"variante": variante, "u": u, "bem": bem, "p1": p1, "p2": p1 + dp, "L": L}


def _q8(rnd, t):
    p1, p2, L, u, bem = t["p1"], t["p2"], t["L"], t["u"], t["bem"]
    if t["variante"] == "marginal":
        regra = ("Acima de %d %s por mês, **só o consumo que excede %d %s** paga %d CVE por %s."
                 % (L, u, L, u, p2, u))
        direita = str(p1 * L) + " + " + str(p2) + "(x - " + str(L) + ")"
    else:
        regra = ("Acima de %d %s por mês, **todo o consumo** passa a pagar %d CVE por %s."
                 % (L, u, p2, u))
        direita = str(p2) + "x"
    formula = ("$$T(x)=\\begin{cases}" + str(p1) + "x & 0\\le x\\le " + str(L) + " \\\\ "
               + direita + " & x>" + str(L) + "\\end{cases}$$")
    enun = ("Uma tarifa de %s cobra %d CVE por %s até %d %s por mês. %s A fatura mensal, com $x$ em %s, é\n\n%s\n\n"
            "**(a)** Calcula os limites laterais de $T$ em $x=%d$ e conclui se $T$ é contínua nesse ponto. "
            "**(b)** Calcula as taxas de variação de $T$ à esquerda e à direita de $x=%d$ (o preço marginal de "
            "cada lado) e diz se $T$ é derivável em $x=%d$. **(c)** Interpreta, em termos económicos, o que "
            "acontece à fatura de uma família que passa de %d para %s %s por mês."
            % (bem, p1, u, L, u, regra, u, formula, L, L, L, L, _n(L + 0.1), u))
    if t["variante"] == "marginal":
        res = ("(a) lim⁻ = %d·%d = %d e lim⁺ = %d + %d·0 = %d = T(%d): os limites coincidem com T(%d), logo T é "
               "contínua. (b) À esquerda a taxa é %d CVE/%s e à direita %d CVE/%s: diferentes, logo T′(%d) não "
               "existe (o gráfico tem um bico). (c) A fatura não salta: T(%s) = %s CVE, apenas %s CVE acima de "
               "T(%d); só os %s %s a mais pagam o preço mais alto (%d CVE/%s)."
               % (p1, L, p1 * L, p1 * L, p2, p1 * L, L, L, p1, u, p2, u, L, _n(L + 0.1),
                  _n(p1 * L + p2 * 0.1), _n(p2 * 0.1), L, _n(0.1), u, p2, u))
    else:
        res = ("(a) lim⁻ = %d·%d = %d e lim⁺ = %d·%d = %d: diferentes, o limite não existe e T é descontínua "
               "(salto de %d CVE). (b) Fora de x = %d, T′ = %d (esquerda) e %d (direita); em x = %d não é "
               "derivável, porque nem é contínua. (c) Passar de %d para %s %s faz a fatura saltar de %d para "
               "%s CVE: um pequeno aumento de consumo gera um grande aumento da fatura, porque todo o consumo "
               "passa a pagar o preço mais alto."
               % (p1, L, p1 * L, p2, L, p2 * L, (p2 - p1) * L, L, p1, p2, L, L, _n(L + 0.1), u, p1 * L,
                  _n(p2 * (L + 0.1))))
    criterios = [("(a) limites laterais corretos e conclusão sobre a continuidade", 1.0),
                 ("(b) taxas laterais corretas e conclusão sobre a derivabilidade", 0.75),
                 ("(c) interpretação económica correta", 0.75)]
    return {"id": "q8", "aula": 4, "tipo": "aberta", "pontos": 2.5, "enunciado": enun,
            "resolucao": res, "criterios": criterios, "params": dict(t)}


# ===================================================== Q9 (Aula 5)
def _q9(rnd):
    c = rnd.choice([2, 3, 4, 5])
    qs = rnd.choice([10, 15, 20, 25])
    b = rnd.choice([300, 400, 500, 600])
    F = c * qs * qs
    enun = ("Uma padaria da Praia tem custo diário (CVE) $C(q)=%d+%dq+%dq^2$, com $q$ em "
            "centenas de pães. **(a)** Escreve o custo médio $CMe(q)$ e o custo marginal $C'(q)$. "
            "**(b)** Mostra que, em $q=%d$, o custo médio é igual ao custo marginal e que "
            "$CMe'(%d)=0$. **(c)** Interpreta o resultado: porque é que o custo médio é mínimo "
            "neste ponto?" % (F, b, c, qs, qs))
    marg = b + 2 * c * qs
    res = ("(a) CMe(q) = %d/q + %d + %dq; C′(q) = %d + %dq. (b) CMe(%d) = %d + %d + %d = %d e "
           "C′(%d) = %d + %d = %d: iguais. CMe′(q) = −%d/q² + %d, logo CMe′(%d) = −%d/%d + %d "
           "= 0. (c) Antes de q = %d o marginal está abaixo do médio e puxa-o para baixo; "
           "depois, acima, e puxa-o para cima: o médio é mínimo onde o marginal o corta."
           % (F, b, c, b, 2 * c, qs, F // qs, b, c * qs, marg, qs, b, 2 * c * qs, marg,
              F, c, qs, F, qs * qs, c, qs))
    criterios = [("(a) CMe e C′ corretos", 0.5),
                 ("(b) igualdade CMe = C′ em q* e CMe′(q*) = 0, com cálculo", 1.0),
                 ("(c) interpretação (marginal abaixo/acima do médio; mínimo)", 0.5)]
    return {"id": "q9", "aula": 5, "tipo": "aberta", "pontos": 2.0, "enunciado": enun,
            "resolucao": res, "criterios": criterios,
            "params": {"c": c, "qs": qs, "b": b, "F": F, "marg": marg}}


def gerar_prova(seed):
    rnd = random.Random(seed)
    t = _tarifa(rnd)
    prova = [_q1(rnd), _q2(rnd), _q3(rnd), _q4(rnd), _q5(rnd), _q6(rnd), _q7(rnd), _q8(rnd, t), _q9(rnd)]
    assert abs(sum(q["pontos"] for q in prova) - PONTOS_TOTAL) < 1e-9
    assert {q["aula"] for q in prova} == {1, 2, 3, 4, 5}
    return prova


def gabarito_md(prova, titulo="Gabarito"):
    """Texto em Markdown com enunciados, resoluções e critérios (para o professor)."""
    out = [f"# {titulo}", ""]
    for i, q in enumerate(prova, 1):
        out += [f"## Questão {i} (Aula {q['aula']}, {_n(q['pontos'])} valores)", "", q["enunciado"], ""]
        if q["tipo"] == "escolha":
            out += ["Opções:", ""] + [f"- {o}" for o in q["opcoes"]] + [""]
            out += [f"**Resposta certa:** {q['correta']}", ""]
        elif q["tipo"] == "numerico":
            out += [f"**Resposta:** {_n(q['correta'])}", ""]
        out += [f"**Resolução.** {q['resolucao']}", ""]
        if q["tipo"] == "aberta":
            out += ["**Critérios de correção:**", ""]
            out += [f"- {txt}: {_n(p)}" for txt, p in q["criterios"]] + [""]
    return "\n".join(out)
