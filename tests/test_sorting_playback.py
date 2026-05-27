import unittest

from modes.sorting_playback import SortingPlayback
from sorting.bubble_sort import bubble_sort
from sorting.shell_sort import shell_sort


class PlaybackTest(unittest.TestCase):
    def test_comparison_finishes_both_and_can_replay(self):
        playback = SortingPlayback([4, 1, 3, 2], shell_sort, bubble_sort)
        while not all(playback.current[2]):
            playback.next()
        final = playback.current
        self.assertEqual(final[0], ((1, 2, 3, 4), (1, 2, 3, 4)))
        self.assertGreater(playback.index, 1)
        playback.previous()
        self.assertEqual(playback.next(), final)

    def test_rewind_then_forward_uses_recorded_snapshots(self):
        playback = SortingPlayback([3, 2, 1], bubble_sort)
        playback.next()
        snapshot = playback.next()
        playback.previous()
        self.assertEqual(playback.next(), snapshot)
        while not all(playback.current[2]):
            playback.next()
        self.assertEqual(playback.current[0][0], (1, 2, 3))

    def test_empty_input(self):
        playback = SortingPlayback([], shell_sort)
        playback.next()
        self.assertEqual(playback.current[0], ((),))
        self.assertTrue(playback.current[2][0])


if __name__ == '__main__':
    unittest.main()
