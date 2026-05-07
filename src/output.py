class OutputLogs:
    def __init__(self, filepath: str = "output.log"):
        self.filepath = filepath
        self._lines = []

    def log(self, text: str = ""):
        """
        Imprime en terminal y guarda las líneas para el output
        """
        print(text)
        self._lines.append(text)

    def save(self):
        """
        Imprime todas las líneas en el archivo de output
        """
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(self._lines))
        print(f"\n Resultados guardados en {self.filepath}")