import unittest
from unittest.mock import patch

from calibrate import evaluate
import reviews


def note(key, parent):
    return dict(forum_id="F", forum_title="Test", note_id=key, note_replyto=parent,
                note_created=1, note_type="comment", note_text="text")


class ReviewTests(unittest.TestCase):
    @patch("reviews.request")
    def test_pages_and_missing_parent(self, request):
        rows = [note(str(i), "F") for i in range(100)] + [note("a", "1"), note("b", "missing")]
        request.side_effect = [dict(num_rows_total=102, rows=[dict(row=r) for r in page])
                               for page in (rows[:100], rows[100:])]
        result = reviews.fetch("F", "hf")
        self.assertEqual(request.call_args.kwargs["offset"], 100)
        self.assertEqual(result["children"]["1"], ["a"])
        self.assertEqual(result["detached"], ["b"])
        self.assertEqual(len(result["roots"]), 100)

    @patch("reviews.request")
    def test_fallback(self, request):
        root = dict(forum="F", id="F", content={"title": {"value": "Paper"}})
        review = dict(forum="F", id="R", replyto="F", invitations=["demo/-/Official_Review"],
                      content={"rating": {"value": 4}})
        request.side_effect = [dict(partial=True), dict(notes=[root, review], count=2)]
        result = reviews.fetch("F", "auto")
        self.assertEqual(result["counts"], {"official_review": 1})
        self.assertEqual(result["notes"]["R"]["text"], "rating: 4")

    @patch("reviews.pages")
    def test_cycle(self, pages):
        pages.return_value = [note("a", "b"), note("b", "a")]
        with self.assertRaises(ValueError):
            reviews.fetch("F", "hf")

    def test_paired(self):
        row = dict(forum_id="F", human=["a", "b"], baseline=["a", "c"], calibrated=["a", "b", "c"])
        self.assertAlmostEqual(evaluate([row])["delta"], 0.3)
        with self.assertRaises(ValueError):
            evaluate([row, row])


if __name__ == "__main__":
    unittest.main()
