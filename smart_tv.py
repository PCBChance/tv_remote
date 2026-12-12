from television import Television


class SmartTV(Television):
    """A Television with a louder volume and channels you can skip and it keeps Television's 4 channels (0 to 3): CNN, NFL, PBS and Food Network."""

    MAX_VOLUME = 10

    def __init__(self) -> None:
        """This makes our SmartTV. It starts off, like a normal Television, with no skipped channels."""
        super().__init__()
        self.__skipped = []

    def get_skipped(self) -> list:
        """This returns the list of skipped channels."""
        return self.__skipped

    def is_skipped(self, channel: int) -> bool:
        """This checks if a channel is skipped."""
        return channel in self.__skipped

    def go_to_channel(self, channel: int) -> str:
        """This is how we jumps straight to a channel when the TV is on (number buttons, slider, typed number)."""
        if channel < self.MIN_CHANNEL or channel > self.MAX_CHANNEL:
            return f"Channels go from {self.MIN_CHANNEL} to {self.MAX_CHANNEL}."
        else:
            if self.get_status():
                self.set_channel(channel)
            return ""

    def skip(self, channel: int) -> str:
        """This skips a channel, or stops skipping it if it is already skipped (works like power and mute)."""
        number_of_channels = self.MAX_CHANNEL - self.MIN_CHANNEL + 1
        if channel < self.MIN_CHANNEL or channel > self.MAX_CHANNEL:
            return f"Channels go from {self.MIN_CHANNEL} to {self.MAX_CHANNEL}."
        elif channel in self.__skipped:
            self.__skipped.remove(channel)
            return ""
        elif len(self.__skipped) == number_of_channels - 1:
            return "At least one channel has to stay unskipped."
        else:
            self.__skipped.append(channel)
            return ""

    def channel_up(self) -> None:
        """Goes up one channel like a normal Television, then keeps going past any skipped channels."""
        super().channel_up()
        for step in range(self.MAX_CHANNEL):
            if self.is_skipped(self.get_channel()):
                super().channel_up()

    def channel_down(self) -> None:
        """Goes down one channel like a normal Television, then keeps going past any skipped channels."""
        super().channel_down()
        for step in range(self.MAX_CHANNEL):
            if self.is_skipped(self.get_channel()):
                super().channel_down()
