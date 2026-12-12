from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QMainWindow

from channel_guide import ChannelGuide
from gui import Ui_MainWindow
from settings_file import SettingsFile
from smart_tv import SmartTV

#Colors for messages
RED = "#ff6b6b"
YELLOW = "#facc15"
BLUE = "#93c5fd"


class Logic(QMainWindow, Ui_MainWindow):
    """This handles every remote button and keeps the TV screen up to date."""

    def __init__(self) -> None:
        """Build the window, load the channels and saved settings, and connect the buttons."""
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())  # the window can't be resized

        self.__tv = SmartTV()
        self.__settings = SettingsFile("data/tv_settings.csv")
        self.__guide = ChannelGuide("data/channels.csv", "images")
        message = "Press Power to turn the TV on."
        color = BLUE
        if self.__guide.has_channels() == False:
            message = "The channel list could not be loaded, so only channel numbers will show."
            color = YELLOW

        problem = self.__settings.load(self.__tv)
        if problem != "":
            self.__tv = SmartTV()  # start fresh
            message = problem
            color = YELLOW

        self.__number_buttons = [self.button_0, self.button_1, self.button_2, self.button_3]
        self.slider_channel.setMaximum(SmartTV.MAX_CHANNEL)
        self.progress_volume.setMaximum(SmartTV.MAX_VOLUME)

        self.button_power.clicked.connect(self.power)
        self.button_mute.clicked.connect(self.mute)
        self.button_channel_up.clicked.connect(self.channel_up)
        self.button_channel_down.clicked.connect(self.channel_down)
        self.button_volume_up.clicked.connect(self.volume_up)
        self.button_volume_down.clicked.connect(self.volume_down)
        self.button_go.clicked.connect(self.go_to_typed_channel)
        self.input_channel.returnPressed.connect(self.go_to_typed_channel)
        self.slider_channel.sliderReleased.connect(self.slider_moved)
        self.checkbox_skip.clicked.connect(self.skip_clicked)
        self.button_0.clicked.connect(self.press_0)
        self.button_1.clicked.connect(self.press_1)
        self.button_2.clicked.connect(self.press_2)
        self.button_3.clicked.connect(self.press_3)

        self.update_screen()
        self.show_message(message, color)

    #buttons
    def power(self) -> None:
        """Turns the TV on or off."""
        self.__tv.power()
        if self.__tv.get_status():
            self.after_change("TV is on.", BLUE)
        else:
            self.after_change("TV is off.", BLUE)

    def mute(self) -> None:
        """Mutes or unmutes the TV."""
        self.__tv.mute()
        if self.__tv.get_muted():
            self.after_change("Muted.", BLUE)
        else:
            self.after_change("Sound is back on.", BLUE)

    def channel_up(self) -> None:
        """Goes up one channel."""
        self.__tv.channel_up()
        self.after_change("", BLUE)

    def channel_down(self) -> None:
        """Goes down one channel."""
        self.__tv.channel_down()
        self.after_change("", BLUE)

    def volume_up(self) -> None:
        """Turns the volume up."""
        if self.__tv.get_volume() == SmartTV.MAX_VOLUME:
            message = "Volume is already at the max."
        else:
            message = ""
        self.__tv.volume_up()
        self.after_change(message, YELLOW)

    def volume_down(self) -> None:
        """Turns the volume down."""
        if self.__tv.get_volume() == SmartTV.MIN_VOLUME:
            message = "Volume is already at the min."
        else:
            message = ""
        self.__tv.volume_down()
        self.after_change(message, YELLOW)

    def press_0(self) -> None:
        """Jumps to channel 0 (CNN)."""
        self.go_to(0)

    def press_1(self) -> None:
        """Jumps to channel 1 (NFL)."""
        self.go_to(1)

    def press_2(self) -> None:
        """Jumps to channel 2 (PBS)."""
        self.go_to(2)

    def press_3(self) -> None:
        """Jumps to channel 3 (Food Network)."""
        self.go_to(3)

    def go_to_typed_channel(self) -> None:
        """Jumps to the channel typed in the box."""
        text = self.input_channel.text().strip()
        self.input_channel.clear()
        if text == "":
            self.show_message("Type a channel number first.", RED)
        elif text.isdigit():
            self.go_to(int(text))
        else:
            self.show_message("Channel must be a number.", RED)

    def slider_moved(self) -> None:
        """Jumps to the channel the slider was let go on."""
        self.go_to(self.slider_channel.value())

    def skip_clicked(self) -> None:
        """Skips the current channel, or stops skipping it if it is already skipped."""
        channel = self.__tv.get_channel()
        problem = self.__tv.skip(channel)
        if problem != "":
            self.update_screen()  # un-ticks the box again
            self.show_message(problem, RED)
        elif self.__tv.is_skipped(channel):
            self.after_change(f"Channel {channel} will be skipped by Channel Up / Down.", BLUE)
        else:
            self.after_change(f"Channel {channel} is no longer skipped.", BLUE)

    #helpers
    def go_to(self, channel: int) -> None:
        """This jumps to a channel or shows an error if it doesn't exist."""
        problem = self.__tv.go_to_channel(channel)
        if problem != "":
            self.update_screen()
            self.show_message(problem, RED)
        else:
            self.after_change("", BLUE)

    def after_change(self, message: str, color: str) -> None:
        """This redraws the screen, shows a message, and saves the settings."""
        self.update_screen()
        self.show_message(message, color)
        self.__settings.save(self.__tv)

    def update_screen(self) -> None:
        """Makes the screen, slider, volume bar and buttons match the TV."""
        tv_on = self.__tv.get_status()
        channel = self.__tv.get_channel()
        volume = self.__tv.get_volume()
        muted = self.__tv.get_muted()

        # Buttons only work while the TV is on
        controls = self.__number_buttons + [self.input_channel, self.button_go, self.button_mute,self.button_channel_up, self.button_channel_down,self.button_volume_up, self.button_volume_down,self.checkbox_skip, self.slider_channel]
        for control in controls:
            control.setEnabled(tv_on)

        self.slider_channel.setValue(channel)
        self.checkbox_skip.setChecked(self.__tv.is_skipped(channel))

        # Volume bar is disabled while muted
        self.progress_volume.setValue(volume)
        self.progress_volume.setEnabled(tv_on == True and muted == False)

        if tv_on:
            self.button_power.setText("Power Off")
        else:
            self.button_power.setText("Power On")
        if muted:
            self.button_mute.setText("Unmute")
        else:
            self.button_mute.setText("Mute")

        if tv_on == False:
            self.label_screen.clear()
            self.label_screen.setText("OFF")
            self.label_channel_info.setText("TV is off")
        else:
            name = self.__guide.get_name(channel)
            image = self.__guide.get_image(channel)

            if image == "":
                self.label_screen.clear()
                self.label_screen.setText(name)
            else:
                self.label_screen.setPixmap(QPixmap(image))

            if self.__tv.is_skipped(channel):
                self.label_channel_info.setText(f"CH {channel}  ·  {name}  (skipped)")
            else:
                self.label_channel_info.setText(f"CH {channel}  ·  {name}")

    def show_message(self, text: str, color: str) -> None:
        """This shows a colored message under the volume bar."""
        self.label_message.setStyleSheet(f"color: {color};")
        self.label_message.setText(text)
