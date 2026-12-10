import MonteCarlo as MC
import Input as I

class Player:
    def __init__(self,board):
        self.MyBoard = board
        self.MonteCarlo = MC.MonteCarlo(self)
        pass

    def MakeDecision(self):
        print("SHOULD NOT GET HERE")
        pass


class Human(Player):

    def MakeDecision(self):
        i = int(input())
        return True, i

        if I.mousePressed:
            print(str(I.mouseX) + " " + str(I.mouseY) + "\n")
            return True, i
        return False, 0
        

class Bot(Player):
    def __init__(self, board, iterations: int = 1000, exploration: float = 1.414):
        super().__init__(board)
        self.Iterations = iterations
        self.Exploration = exploration


    def MakeDecision(self):
        bestmove = self.MonteCarlo.Run(iterations=self.Iterations, exploration=self.Exploration)
        
        if bestmove is None:
            return False, None
        
        return True, bestmove
