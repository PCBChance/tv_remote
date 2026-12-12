class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """The tv is not muted, the volume is set to the min, the channel is set to the min, and the tv is off."""
        self.__muted = False
        self.__volume = self.MIN_VOLUME
        self.__channel = self.MIN_CHANNEL
        self.__status = False

    def power(self) -> None:
        """This turns the TV on if it's off, and off if it's on"""
        if self.__status:
            self.__status = False
        else:
            self.__status = True

    def mute(self) -> None:
        """This mutes the TV if it's unmuted, and unmutes it if it's muted, but only when the TV is on"""
        if self.__status:
            if self.__muted:
                self.__muted = False
            else:
                self.__muted = True

    def channel_up(self) -> None:
        """This raises the channel by one when the TV is on. If it's at the max channel, it goes back to the min channel"""
        if self.__status:
            if self.__channel < self.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = self.MIN_CHANNEL

    def channel_down(self) -> None:
        """This lowers the channel by one when the TV is on. If it's at the min channel, it goes back to the max channel"""
        if self.__status:
            if self.__channel > self.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = self.MAX_CHANNEL

    def volume_up(self) -> None:
        """This raises the volume by one when the TV is on and unmutes it. If it's already at the max volume, it stays there."""
        if self.__status:
            self.__muted = False
            if self.__volume < self.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """This lowers the volume by one when the TV is on, and unmutes the TV. If it's already at the min volume, it stays there."""
        if self.__status:
            self.__muted = False
            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def get_status(self) -> bool:
        """Returns True if the TV is on."""
        return self.__status

    def get_muted(self) -> bool:
        """Returns True if the TV is muted."""
        return self.__muted

    def get_volume(self) -> int:
        """Returns the real volume, even while muted."""
        return self.__volume

    def get_channel(self) -> int:
        """Returns the current channel."""
        return self.__channel

    def set_channel(self, channel: int) -> None:
        """Sets the channel directly. Channels outside MIN_CHANNEL to MAX_CHANNEL are ignored."""
        if channel >= self.MIN_CHANNEL and channel <= self.MAX_CHANNEL:
            self.__channel = channel

    def set_volume(self, volume: int) -> None:
        """Sets the volume directly. Volumes outside MIN_VOLUME to MAX_VOLUME are ignored."""
        if volume >= self.MIN_VOLUME and volume <= self.MAX_VOLUME:
            self.__volume = volume

    def set_muted(self, muted: bool) -> None:
        """This sets the mute option directly."""
        self.__muted = muted

    def __str__(self) -> str:
        """This returns the tv's power, volume, and channel as a string. If the tv is muted the volume shows as the min"""
        if self.__muted:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
