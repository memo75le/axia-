import unittest

from orchestration.runtime.segmenter import (
    iter_line_segments, iter_record_segments, iter_token_segments
)


class SegmenterTests(unittest.TestCase):
    def test_records_are_streamed_in_bounded_chunks(self):
        records = ({"code":f"ESCO-{n}","label":f"Job {n}"} for n in range(7))
        segments = list(iter_record_segments(records,"ESCO","code",3))
        self.assertEqual([len(s.source_scope["record_ids"]) for s in segments],[3,3,1])
        self.assertTrue(all(len(s.payload) <= 3 for s in segments))
        self.assertEqual(segments[0].source_scope["source_ids"],["ESCO"])

    def test_lines_are_split_without_changing_order(self):
        segments = list(iter_line_segments(iter(["a\n","b\n","c\n","d\n"]),"ROME-4.0",2))
        self.assertEqual([s.payload for s in segments],["a\nb\n","c\nd\n"])
        self.assertEqual(segments[1].source_scope["record_ids"],["line:3","line:4"])

    def test_token_chunks_respect_token_counter(self):
        counter = lambda text: len(text.split())
        segments = list(iter_token_segments(iter(["one two\n","three\n","four five six\n"]),"ONET",counter,3))
        self.assertTrue(all(counter(s.payload) <= 3 for s in segments))

    def test_rejects_oversized_single_line(self):
        with self.assertRaises(ValueError):
            list(iter_token_segments(iter(["one two three four\n"]),"ONET",lambda s:len(s.split()),3))


if __name__ == "__main__":
    unittest.main()
