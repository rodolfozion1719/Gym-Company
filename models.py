class Serie:
    def __init__(self,reps,peso,rpe=None):
        if peso < 0:
            raise ValueError("Não existe peso negativo, coloque um peso que seja válido!")

        if reps < 1:
            raise ValueError("Não existe 0 repetições ou repetição negativa, coloque repetições que sejam válidas!")

        if reps > 25:
            raise ValueError("Ninguém faz mais que 25 repetições!!, coloque repetições válidas")
        if rpe is not None and (rpe <1 or rpe >10):
            raise ValueError("Não tem como essa série ser válida")

        self.reps = reps
        self.peso = peso
        self.rpe = rpe

    def volume(self):
        return self.reps * self.peso