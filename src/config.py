from typing import TextIO


class Config:

    def __init__(self, file: TextIO) -> None:
        self._errors = []
        self._file = file
        self._content = {}
        
        try:
            while (True):
                line = file.readline()
                if (line == ""):
                    break
                line = line.strip().split("=")
                if(len(line) != 2 or line[0][0] == "#"):
                    continue
                self._content.update({line[0]: line[1]})
        except Exception as e:
            self._errors.append(e)

        try:
            self._width = int(self._content["WIDTH"])
        except:
            self._errors.append("Warning, failed to extract WIDTH, defaulting to 5")
            self._width = 5

        try:
            self._height = int(self._content["HEIGHT"])
        except:
            self._errors.append("Warning, failed to extract HEIGHT, defaulting to 5")
            self._height = 5

        try:
            entry = self._content["ENTRY"].strip()[1:-1].split(",")
            if (len(entry) != 2):
                raise Exception()
            self._entry = (int(entry[0].strip()), int(entry[1].strip()))
        except:
            self._errors.append("Warning, failed to extract ENTRY, defaulting to (0, 0)")
            self._entry = (0, 0)

        try:
            ex = self._content["EXIT"].strip()[1:-1].split(",")
            if (len(ex) != 2):
                raise Exception()
            self._exit = (int(ex[0].strip()), int(ex[1].strip()))
        except:
            error = f"Warning, failed to extract EXIT,"
            error += "defaulting to ({height - 1}, {width - 1})"
            self._errors.append(error)
            self._exit = (height - 1, width - 1)

        try:
            self._output = self._content["OUTPUT_FILE"]
        except:
            self._errors.append("Warning, failed to extract OUTPUT_FILE, defaulting to output_maze.txt")
            self._output = "output_maze.txt"

        try:
            perfect = self._content["PERFECT"].strip().lower()
            if (perfect == "true"):
                self._perfect = True
            elif (perfect == "false"):
                self._perfect = False
            else:
                raise Exception()
        except:
            self._errors.append("Warning, failed to extract PERFECT, defaulting to False")
            self._perfect = False