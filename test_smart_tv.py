import unittest

from smart_tv import SmartTV


class TestSmartTV(unittest.TestCase):
    """Unit tests for the SmartTV class."""

    def test_init(self) -> None:
        """A new SmartTV is off, on channel 0, volume 0, with nothing skipped."""
        tv = SmartTV()
        self.assertEqual(str(tv), "Power = False, Channel = 0, Volume = 0")
        self.assertEqual(tv.get_skipped(), [])

    def test_go_to_channel(self) -> None:
        """Jumping to a channel only works when the TV is on, and bad channels give a message."""
        tv = SmartTV()
        tv.go_to_channel(2)
        self.assertEqual(str(tv), "Power = False, Channel = 0, Volume = 0")
        tv.power()
        tv.go_to_channel(2)
        self.assertEqual(str(tv), "Power = True, Channel = 2, Volume = 0")
        self.assertEqual(tv.go_to_channel(4), "Channels go from 0 to 3.")
        self.assertEqual(str(tv), "Power = True, Channel = 2, Volume = 0")

    def test_skip(self) -> None:
        """skip turns skipping on, and calling it again turns it off."""
        tv = SmartTV()
        tv.skip(1)
        self.assertTrue(tv.is_skipped(1))
        tv.skip(1)
        self.assertFalse(tv.is_skipped(1))
        self.assertEqual(tv.skip(4), "Channels go from 0 to 3.")

    def test_channel_up_skips(self) -> None:
        """Channel Up jumps over a skipped channel and wraps from the max to the min."""
        tv = SmartTV()
        tv.power()
        tv.skip(1)
        tv.channel_up()
        self.assertEqual(str(tv), "Power = True, Channel = 2, Volume = 0")
        tv.go_to_channel(3)
        tv.skip(0)
        tv.channel_up()
        self.assertEqual(str(tv), "Power = True, Channel = 2, Volume = 0")

    def test_channel_down_skips(self) -> None:
        """Channel Down wraps from the min to the max and jumps over a skipped channel."""
        tv = SmartTV()
        tv.power()
        tv.skip(3)
        tv.channel_down()
        self.assertEqual(str(tv), "Power = True, Channel = 2, Volume = 0")

    def test_cannot_skip_every_channel(self) -> None:
        """At least one channel has to stay unskipped."""
        tv = SmartTV()
        tv.skip(0)
        tv.skip(1)
        tv.skip(2)
        self.assertEqual(tv.skip(3), "At least one channel has to stay unskipped.")
        self.assertFalse(tv.is_skipped(3))

    def test_volume_limits(self) -> None:
        """Volume stops at 10 going up and at 0 going down."""
        tv = SmartTV()
        tv.power()
        for number in range(15):
            tv.volume_up()
        self.assertEqual(str(tv), "Power = True, Channel = 0, Volume = 10")
        for number in range(15):
            tv.volume_down()
        self.assertEqual(str(tv), "Power = True, Channel = 0, Volume = 0")


if __name__ == "__main__":
    unittest.main()
