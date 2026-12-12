import csv
import os

from smart_tv import SmartTV


class SettingsFile:
    """This saves the TV's settings to data/tv_settings.csv and loads them back."""

    def __init__(self, file_name: str) -> None:
        """This remembers where the settings file is."""
        self.__file_name = file_name

    def save(self, tv: SmartTV) -> None:
        """his saves the TV's channel, volume, mute and skipped channels."""
        skipped_text = ""
        for channel in tv.get_skipped():
            skipped_text = skipped_text + str(channel) + " "

        with open(self.__file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["setting", "value"])
            writer.writerow(["channel", tv.get_channel()])
            writer.writerow(["volume", tv.get_volume()])
            writer.writerow(["muted", tv.get_muted()])
            writer.writerow(["skipped", skipped_text.strip()])

    def load(self, tv: SmartTV) -> str:
        """This loads saved settings into the TV. The TV still starts off."""
        if os.path.exists(self.__file_name) == False:
            return ""  # first time running, nothing saved yet

        with open(self.__file_name, "r", newline="") as file:
            rows = list(csv.reader(file))

        if len(rows) != 5 or len(rows[1]) != 2 or len(rows[2]) != 2 or len(rows[3]) != 2 or len(rows[4]) != 2:
            return "The saved settings were broken, so the TV is back to its defaults."

        channel_text = rows[1][1]
        volume_text = rows[2][1]
        muted_text = rows[3][1]
        skipped_text = rows[4][1]

        if channel_text.isdigit() == False or volume_text.isdigit() == False:
            return "The saved settings were broken, so the TV is back to its defaults."
        if muted_text != "True" and muted_text != "False":
            return "The saved settings were broken, so the TV is back to its defaults."

        tv.set_channel(int(channel_text))
        tv.set_volume(int(volume_text))
        tv.set_muted(muted_text == "True")
        for part in skipped_text.split():
            if part.isdigit():
                tv.skip(int(part))
        return ""
