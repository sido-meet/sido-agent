import unittest

from manuscript_check import scan


class ManuscriptCheck(unittest.TestCase):
    def test_prose_and_citations(self):
        hits = scan(r"""A A verifier can leverage data to facilitate review.
We decouple the two stages.
\citep[see][p. 3]{a,b,c,d,e,f} consistently
\caption{TODO..}""")
        self.assertEqual([(line, rule) for line, rule, _ in hits], [
            (1, "plain-help"), (1, "plain-use"), (1, "repeat"),
            (3, "citation-density"), (3, "evidence"),
            (4, "placeholder"), (4, "punctuation")])

    def test_skip_nonprose(self):
        self.assertEqual(scan(r"""% TODO A A
\begin{equation}A A = 0\end{equation}
\begin{verbatim}TODO leverage\end{verbatim}
$A A$ \[X X\] \cite{leverage,help} \label{TODO}
We decouple the encoder and decoder."""), [])

    def test_cost_lookup_preserves_evidence(self):
        for formula in ("C_gate", "3C_gate"):
            line = f"Encoder forwards: ${formula}$"
            self.assertEqual(scan("\n" + line, ["C_gate"]), [(2, "location", line)])

    def test_lookup_reports_each_line_once(self):
        text = "x" * 120 + " C_gate vs 3C_gate"
        hits = scan(text, ["C_gate", "3C_gate"])
        self.assertEqual(len(hits), 1)
        self.assertIn("C_gate vs 3C_gate", hits[0][2])

    def test_density_and_line_break(self):
        self.assertEqual(scan("the\nthe results")[0][:2], (1, "repeat"))
        self.assertEqual(scan("a b " * 20), [])
        self.assertEqual(scan("a b " * 21)[0][1], "long-sentence")


if __name__ == "__main__":
    unittest.main()
