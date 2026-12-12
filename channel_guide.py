import csv
import os


class ChannelGuide:
    """Knows each channel's name and picture, loaded from data/channels.csv."""

    def __init__(self, csv_file: str, image_folder: str) -> None:
        """This loads the channel list. If the file is missing, every channel just shows its number."""
        self.__names = {}
        self.__images = {}
        if os.path.exists(csv_file):
            with open(csv_file, "r", newline="") as file:
                rows = list(csv.reader(file))
            for row in rows[1:]:
                if len(row) == 3 and row[0].isdigit():
                    number = int(row[0])
                    self.__names[number] = row[1]
                    self.__images[number] = image_folder + "/" + row[2]

    def has_channels(self) -> bool:
        """This returns True if the channel list was loaded."""
        return len(self.__names) > 0

    def get_name(self, number: int) -> str:
        """This returns a channel's name."""
        if number in self.__names:
            return self.__names[number]
        else:
            return f"Channel {number}"

    def get_image(self, number: int) -> str:
        """This returns the path to a channel's picture."""
        if number in self.__images and os.path.exists(self.__images[number]):
            return self.__images[number]
        else:
            return ""
